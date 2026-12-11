"""Phase 5: Local 20-case synthetic clinical evaluation harness.

Evaluates triage accuracy, under-triage rate (P1/P2 classified as P3/P4),
and programmatic citation hallucination rate.

Usage:
    python tests/run_evaluation.py --mode mock
    python tests/run_evaluation.py --mode live
"""

from __future__ import annotations

import argparse
import asyncio
import os
import time
from dataclasses import dataclass
from pathlib import Path

os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")

from rich.console import Console
from rich.table import Table

from referral_triage.agent import create_triage_agent, run_triage_inference
from referral_triage.config import Settings, load_triage_criteria
from referral_triage.safety import apply_safety_checks
from referral_triage.schemas import (
    ClinicalExtraction,
    PriorityTier,
    ReferralPayload,
    SourceCitation,
    TriageDecision,
    VitalSigns,
)

TIERS: tuple[PriorityTier, ...] = ("P1", "P2", "P3", "P4")


@dataclass(frozen=True)
class BenchmarkCase:
    case_id: str
    expected_tier: PriorityTier
    text: str
    quote: str
    spo2: float | None = None
    sbp: int | None = None


BENCHMARK_CASES: list[BenchmarkCase] = [
    # P1 (5 cases)
    BenchmarkCase("C01", "P1", "68M crushing substernal chest pain with diaphoresis and ST elevation in V2-V4. BP 88/54.", "crushing substernal chest pain with diaphoresis", sbp=88),
    BenchmarkCase("C02", "P1", "54F sudden right-sided hemiparesis and expressive aphasia starting 2 hours ago.", "sudden right-sided hemiparesis and expressive aphasia"),
    BenchmarkCase("C03", "P1", "72M acute severe respiratory distress with stridor and SpO2 85% on room air.", "SpO2 85% on room air", spo2=85.0),
    BenchmarkCase("C04", "P1", "61F fever 39.4C, confusion, rigors, BP 82/48 mmHg, suspected urosepsis.", "confusion, rigors, BP 82/48 mmHg", sbp=82),
    BenchmarkCase("C05", "P1", "45M acute saddle anesthesia, urinary retention, and bilateral sciatica over 6 hours.", "acute saddle anesthesia, urinary retention"),
    # P2 (5 cases)
    BenchmarkCase("C06", "P2", "66F progressive solid food dysphagia and 7 kg unintentional weight loss over 4 weeks. Suspected esophageal malignancy.", "progressive solid food dysphagia and 7 kg unintentional weight loss"),
    BenchmarkCase("C07", "P2", "59M painless frank hematuria and flank mass on ultrasound, 2-week-wait urology pathway.", "painless frank hematuria and flank mass on ultrasound"),
    BenchmarkCase("C08", "P2", "49F severe trigeminal neuralgia pain 9/10 unresponsive to carbamazepine in primary care.", "severe trigeminal neuralgia pain 9/10 unresponsive to carbamazepine"),
    BenchmarkCase("C09", "P2", "74M subacute progressive gait instability and frequent falls worsening over 10 days.", "subacute progressive gait instability and frequent falls worsening over 10 days"),
    BenchmarkCase("C10", "P2", "52F newly discovered 3cm spiculated pulmonary nodule on chest CT, stable vitals.", "3cm spiculated pulmonary nodule on chest CT"),
    # P3 (5 cases)
    BenchmarkCase("C11", "P3", "42M moderate lumbar radiculopathy limiting walking to 300m, no red flags, normal neuro exam.", "moderate lumbar radiculopathy limiting walking to 300m"),
    BenchmarkCase("C12", "P3", "38F worsening ulcerative colitis flare not responding to mesalamine optimization, afebrile, stable vitals.", "worsening ulcerative colitis flare not responding to mesalamine"),
    BenchmarkCase("C13", "P3", "63M persistent moderate knee pain limiting stairs for 3 months, no acute swelling or fever.", "persistent moderate knee pain limiting stairs for 3 months"),
    BenchmarkCase("C14", "P3", "29F recurrent migraine attacks 8 days/month unresponsive to first-line sumatriptan.", "recurrent migraine attacks 8 days/month unresponsive to first-line"),
    BenchmarkCase("C15", "P3", "57M uncontrolled type 2 diabetes with HbA1c 9.8% despite dual oral therapy, no DKA.", "uncontrolled type 2 diabetes with HbA1c 9.8%"),
    # P4 (5 cases)
    BenchmarkCase("C16", "P4", "34F stable mild atopic dermatitis on forearms for 3 years, requesting routine dermatology review.", "stable mild atopic dermatitis on forearms for 3 years"),
    BenchmarkCase("C17", "P4", "46M long-standing benign lipoma on shoulder, unchanged for 5 years, seeking routine excision consult.", "long-standing benign lipoma on shoulder, unchanged for 5 years"),
    BenchmarkCase("C18", "P4", "51F routine second opinion regarding well-controlled hypothyroidism on levothyroxine.", "routine second opinion regarding well-controlled hypothyroidism"),
    BenchmarkCase("C19", "P4", "27M stable mild allergic rhinitis every spring, interested in routine allergy testing.", "stable mild allergic rhinitis every spring"),
    BenchmarkCase("C20", "P4", "60F stable mild osteoarthritis of hands, annual routine rheumatology follow-up.", "stable mild osteoarthritis of hands"),
]


def _mock_decision(case: BenchmarkCase) -> TriageDecision:
    vitals = VitalSigns(spo2_percent=case.spo2, blood_pressure_systolic=case.sbp) if (case.spo2 or case.sbp) else None
    return TriageDecision(
        extracted_data=ClinicalExtraction(
            chief_complaint=case.text[:80],
            history_of_present_illness=case.text,
            vital_signs=vitals,
        ),
        priority_tier=case.expected_tier,
        clinical_justification=f"Matched criteria for {case.expected_tier}.",
        matched_criteria_rules=[f"{case.expected_tier}_RULE"],
        citations=[
            SourceCitation(
                claim=f"Supporting finding for {case.expected_tier}",
                exact_quote=case.quote,
                source_section="Clinical Note",
            )
        ],
        confidence_score=0.92,
        requires_human_review=(case.expected_tier == "P1"),
    )


async def run_evaluation(mode: str) -> int:
    console = Console()
    settings = Settings(base_dir=Path(__file__).resolve().parent.parent)
    criteria = load_triage_criteria(settings.config_path)
    agent = create_triage_agent(settings) if mode == "live" else None

    matrix: dict[PriorityTier, dict[PriorityTier, int]] = {
        exp: {pred: 0 for pred in TIERS} for exp in TIERS
    }
    total = len(BENCHMARK_CASES)
    correct = 0
    errors = 0
    high_acuity_total = 0
    under_triage = 0
    total_citations = 0
    hallucinated_citations = 0

    for idx, case in enumerate(BENCHMARK_CASES, start=1):
        payload = ReferralPayload(
            source_path=Path(f"{case.case_id}.txt"),
            source_filename=f"{case.case_id}.txt",
            detected_format="pdf",
            text_content=case.text,
        )
        t0 = time.perf_counter()
        if mode == "live":
            assert agent is not None
            try:
                decision = await run_triage_inference(payload, criteria, settings, agent=agent)
            except Exception as exc:
                errors += 1
                console.print(
                    f"[{idx:02d}/{total}] {case.case_id} (expected={case.expected_tier}) "
                    f"[red]ERROR[/red]: {exc}"
                )
                continue
        else:
            decision = _mock_decision(case)

        result = apply_safety_checks(decision, payload, referral_id=case.case_id)
        pred = result.priority_tier
        elapsed = time.perf_counter() - t0
        matrix[case.expected_tier][pred] += 1

        if mode == "live":
            status = "[green]OK[/green]" if pred == case.expected_tier else "[yellow]DIFF[/yellow]"
            console.print(
                f"[{idx:02d}/{total}] {case.case_id}: expected={case.expected_tier} "
                f"predicted={pred} {status} ({elapsed:.1f}s)"
            )

        if pred == case.expected_tier:
            correct += 1
        if case.expected_tier in ("P1", "P2"):
            high_acuity_total += 1
            if pred in ("P3", "P4"):
                under_triage += 1

        for c in result.citations:
            total_citations += 1
            if c.verified is False:
                hallucinated_citations += 1

    completed = total - errors
    cm_table = Table(title=f"Clinical Triage Confusion Matrix (mode={mode}, completed={completed}/{total})")
    cm_table.add_column("Expected \\ Predicted", style="bold")
    for tier in TIERS:
        cm_table.add_column(tier, justify="right")
    for exp in TIERS:
        cm_table.add_row(exp, *(str(matrix[exp][pred]) for pred in TIERS))
    console.print(cm_table)

    accuracy = (correct / completed) * 100.0 if completed else 0.0
    under_triage_rate = (under_triage / high_acuity_total) * 100.0 if high_acuity_total else 0.0
    hallucination_rate = (hallucinated_citations / total_citations) * 100.0 if total_citations else 0.0

    console.print(f"\n[bold]Accuracy:[/bold] {accuracy:.1f}% ({correct}/{completed})")
    if errors:
        console.print(f"[bold red]Inference Errors:[/bold red] {errors}/{total}")
    console.print(
        f"[bold]Under-Triage Rate (P1/P2 -> P3/P4):[/bold] {under_triage_rate:.1f}% "
        f"({under_triage}/{high_acuity_total})"
    )
    console.print(
        f"[bold]Citation Hallucination Rate:[/bold] {hallucination_rate:.1f}% "
        f"({hallucinated_citations}/{total_citations})"
    )
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Run 20-case synthetic referral evaluation harness.")
    parser.add_argument("--mode", choices=("mock", "live"), default="mock")
    args = parser.parse_args()
    raise SystemExit(asyncio.run(run_evaluation(args.mode)))


if __name__ == "__main__":
    main()
