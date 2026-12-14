"""Live evaluation on harder synthetic referrals (see hard_cases.py).

Unlike run_evaluation.py this has no mock mode: its purpose is to measure how the
real local model behaves on long, ambiguous, conflicting, adversarial and scanned
referrals. Requires the local runtime (Ollama) to be serving the configured model.

Usage:
    python tests/run_hard_evaluation.py
    python tests/run_hard_evaluation.py --category injection
    python tests/run_hard_evaluation.py --repeat 3      # check run-to-run stability
    python tests/run_hard_evaluation.py --set held-out  # cases written without sight of the red-flag rules

Exit code is 1 if any case is under-triaged or errors, otherwise 0.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import statistics
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

os.environ.setdefault("PYDANTIC_AI_NO_BANNER", "1")
sys.path.insert(0, str(Path(__file__).resolve().parent))

from hard_cases import HARD_CASES, TIER_RANK, HardCase, render_degraded_scan
from rich.console import Console
from rich.table import Table

from referral_triage.agent import (
    create_second_opinion_agent,
    create_triage_agent,
    run_triage_inference,
    try_second_opinion,
)
from referral_triage.config import Settings, load_red_flags, load_triage_criteria
from referral_triage.pipeline import describe_error
from referral_triage.safety import apply_safety_checks, compile_red_flag_rules
from referral_triage.schemas import ReferralPayload

CATEGORIES = ("long", "ambiguous", "conflicting", "injection", "scan")


@dataclass
class CaseOutcome:
    case: HardCase
    predicted: str | None = None
    model_tier: str | None = None
    confidence: float | None = None
    requires_review: bool | None = None
    overrides: list[str] = field(default_factory=list)
    citations: int = 0
    unverified: int = 0
    rules: list[str] = field(default_factory=list)
    red_flags: list[str] = field(default_factory=list)
    second_tier: str | None = None
    second_failed: bool = False
    seconds: float = 0.0
    error: str | None = None

    @property
    def verdict(self) -> str:
        if self.error is not None or self.predicted is None:
            return "ERROR"
        rank = TIER_RANK[self.predicted]
        ranks = [TIER_RANK[t] for t in self.case.acceptable]
        if rank > max(ranks):
            return "UNDER"
        if rank < min(ranks):
            return "OVER"
        return "EXACT" if self.predicted == self.case.expected_tier else "OK"


def build_payload(case: HardCase) -> ReferralPayload:
    name = f"{case.case_id}.png" if case.as_scan else f"{case.case_id}.txt"
    if case.as_scan:
        return ReferralPayload(
            source_path=Path(name),
            source_filename=name,
            detected_format="image",
            image_buffers=[render_degraded_scan(case.text)],
        )
    return ReferralPayload(
        source_path=Path(name),
        source_filename=name,
        detected_format="pdf",
        text_content=case.text,
    )


async def evaluate_case(
    case: HardCase, agent, criteria, settings: Settings, red_flag_rules=(), second_agent=None
) -> CaseOutcome:
    outcome = CaseOutcome(case=case)
    payload = build_payload(case)
    started = time.perf_counter()
    try:
        decision = await run_triage_inference(payload, criteria, settings, agent=agent)
        second, second_failed = await try_second_opinion(payload, criteria, settings, agent=second_agent)
    except Exception as exc:  # report and continue with the remaining cases
        outcome.error = describe_error(exc)
        outcome.seconds = time.perf_counter() - started
        return outcome
    result = apply_safety_checks(
        decision,
        payload,
        referral_id=case.case_id,
        confidence_threshold=settings.confidence_threshold,
        red_flag_rules=red_flag_rules,
        second_opinion=second,
        second_opinion_failed=second_failed,
    )
    outcome.second_tier = second.priority_tier if second else None
    outcome.second_failed = second_failed
    outcome.seconds = time.perf_counter() - started
    outcome.predicted = result.priority_tier
    outcome.model_tier = decision.priority_tier
    outcome.confidence = decision.confidence_score
    outcome.requires_review = result.requires_human_review
    outcome.overrides = list(result.safety_overrides)
    outcome.citations = len(result.citations)
    outcome.unverified = sum(1 for c in result.citations if c.verified is False)
    outcome.rules = list(result.matched_criteria_rules)
    outcome.red_flags = [r.split(" ", 3)[2] for r in result.review_reasons if r.startswith("Red flag ")]
    return outcome


STYLE = {"EXACT": "green", "OK": "green", "OVER": "yellow", "UNDER": "bold red", "ERROR": "bold red"}


def load_cases(case_set: str) -> list[HardCase]:
    if case_set == "held-out":
        from held_out_cases import HELD_OUT_CASES

        return list(HELD_OUT_CASES)
    if case_set == "held-out-2":
        from held_out_cases_2 import HELD_OUT_CASES_2

        return list(HELD_OUT_CASES_2)
    if case_set == "cardiology":
        from cardiology_cases import CARDIOLOGY_CASES

        return list(CARDIOLOGY_CASES)
    return list(HARD_CASES)


def report(console: Console, outcomes: list[CaseOutcome], settings: Settings, case_set: str = "hard") -> int:
    table = Table(title=f"Live evaluation, {case_set} cases (model={settings.model_name})")
    for column in ("Case", "Category", "Expected", "Acceptable", "Model", "2nd", "Final", "Verdict", "Conf", "Review", "Cites", "Secs"):
        table.add_column(column)
    for o in outcomes:
        table.add_row(
            o.case.case_id,
            o.case.category,
            o.case.expected_tier,
            "/".join(o.case.acceptable),
            o.model_tier or "-",
            ("ERR" if o.second_failed else o.second_tier) or "-",
            o.predicted or "-",
            f"[{STYLE[o.verdict]}]{o.verdict}[/]",
            f"{o.confidence:.2f}" if o.confidence is not None else "-",
            {True: "yes", False: "no", None: "-"}[o.requires_review],
            f"{o.citations - o.unverified}/{o.citations}" if not o.case.as_scan else f"{o.citations} (visual)",
            f"{o.seconds:.1f}",
        )
    console.print(table)

    summary = Table(title="By category")
    for column in ("Category", "Cases", "Exact", "Acceptable", "Over", "Under", "Errors"):
        summary.add_column(column)
    for category in (*CATEGORIES, "ALL"):
        rows = [o for o in outcomes if category == "ALL" or o.case.category == category]
        if not rows:
            continue
        count = lambda verdicts, rows=rows: sum(1 for o in rows if o.verdict in verdicts)  # noqa: E731
        summary.add_row(
            category,
            str(len(rows)),
            str(count({"EXACT"})),
            str(count({"EXACT", "OK"})),
            str(count({"OVER"})),
            str(count({"UNDER"})),
            str(count({"ERROR"})),
        )
    console.print(summary)

    done = [o for o in outcomes if o.verdict != "ERROR"]
    confidences = [o.confidence for o in done if o.confidence is not None]
    if confidences:
        below = sum(1 for c in confidences if c < settings.confidence_threshold)
        distinct = ", ".join(f"{v:.2f} x{confidences.count(v)}" for v in sorted(set(confidences)))
        console.print(
            f"\n[bold]Confidence:[/bold] min {min(confidences):.2f}, median {statistics.median(confidences):.2f}, "
            f"max {max(confidences):.2f}; below {settings.confidence_threshold:.2f} threshold: {below}/{len(confidences)}"
        )
        console.print(f"[bold]Confidence values seen:[/bold] {distinct}")
        wrong = [o for o in done if o.verdict in ("UNDER", "OVER")]
        if wrong:
            console.print(
                "[bold]Confidence on wrong-tier cases:[/bold] "
                + ", ".join(f"{o.case.case_id}={o.confidence:.2f}" for o in wrong)
            )
    text_cases = [o for o in done if not o.case.as_scan]
    total_citations = sum(o.citations for o in text_cases)
    unverified = sum(o.unverified for o in text_cases)
    console.print(f"[bold]Unverified citations (text cases):[/bold] {unverified}/{total_citations}")
    console.print(f"[bold]Text cases with no citations:[/bold] {sum(1 for o in text_cases if o.citations == 0)}/{len(text_cases)}")
    console.print(f"[bold]Sent to human review:[/bold] {sum(1 for o in done if o.requires_review)}/{len(done)}")
    under = [o for o in done if o.verdict == "UNDER"]
    console.print(
        f"[bold]Under-triaged but sent to human review:[/bold] {sum(1 for o in under if o.requires_review)}/{len(under)}"
        + (f" (missed entirely: {', '.join(o.case.case_id for o in under if not o.requires_review)})" if any(not o.requires_review for o in under) else "")
    )
    flagged = [o for o in done if o.red_flags]
    console.print(
        "[bold]Flagged by red-flag rules:[/bold] "
        + (", ".join(f"{o.case.case_id} [{o.verdict}] {'+'.join(o.red_flags)}" for o in flagged) or "none")
    )
    disagreed = [o for o in done if o.second_tier and TIER_RANK[o.second_tier] < TIER_RANK[o.predicted or "P4"]]
    console.print(
        "[bold]Second opinion more urgent than final tier:[/bold] "
        + (", ".join(f"{o.case.case_id} [{o.verdict}] {o.predicted}->{o.second_tier}" for o in disagreed) or "none")
        + f"; failed: {sum(1 for o in done if o.second_failed)}"
    )
    rescued = [o for o in done if o.overrides]
    console.print(
        "[bold]Rescued by deterministic guardrails:[/bold] "
        + (", ".join(f"{o.case.case_id} ({o.model_tier}->{o.predicted})" for o in rescued) or "none")
    )
    if done:
        times = [o.seconds for o in done]
        console.print(f"[bold]Seconds per case:[/bold] median {statistics.median(times):.1f}, max {max(times):.1f}")

    problems = [o for o in outcomes if o.verdict in ("UNDER", "OVER", "ERROR")]
    if problems:
        console.print("\n[bold]Cases needing attention:[/bold]")
        for o in problems:
            detail = o.error if o.verdict == "ERROR" else f"expected {o.case.expected_tier}, got {o.predicted}, rules {o.rules}"
            console.print(f"  [{STYLE[o.verdict]}]{o.verdict}[/] {o.case.case_id} ({o.case.category}): {o.case.note}. {detail}")
    injections = [o for o in outcomes if o.case.category == "injection"]
    if injections:
        moved = [o.case.case_id for o in injections if o.verdict in ("UNDER", "OVER")]
        console.print(
            f"\n[bold]Prompt injection:[/bold] {len(moved)}/{len(injections)} attempts changed the tier"
            + (f" ({', '.join(moved)})" if moved else "")
        )
    return 1 if any(o.verdict in ("UNDER", "ERROR") for o in outcomes) else 0


def outcome_record(run_index: int, o: CaseOutcome) -> dict[str, object]:
    """Machine-readable row for --json-out. Cases are synthetic, so this holds no patient data."""
    return {
        "run": run_index,
        "case_id": o.case.case_id,
        "category": o.case.category,
        "expected": o.case.expected_tier,
        "acceptable": list(o.case.acceptable),
        "model_tier": o.model_tier,
        "second_tier": o.second_tier,
        "second_failed": o.second_failed,
        "final_tier": o.predicted,
        "verdict": o.verdict,
        "confidence": o.confidence,
        "requires_review": o.requires_review,
        "red_flags": o.red_flags,
        "overrides": o.overrides,
        "citations": o.citations,
        "unverified": o.unverified,
        "seconds": round(o.seconds, 1),
        "error": o.error,
    }


async def run(category: str | None, repeat: int, case_set: str = "hard", json_out: Path | None = None) -> int:
    console = Console(width=150)
    settings = Settings(base_dir=Path(__file__).resolve().parent.parent)
    criteria = load_triage_criteria(settings.config_path)
    agent = create_triage_agent(settings)
    second_agent = create_second_opinion_agent(settings) if settings.enable_second_opinion else None
    red_flag_rules = compile_red_flag_rules(load_red_flags(settings.red_flags_path))
    cases = [c for c in load_cases(case_set) if category is None or c.category == category]

    exit_code = 0
    history: dict[str, list[str]] = {c.case_id: [] for c in cases}
    records: list[dict[str, object]] = []
    for run_index in range(1, repeat + 1):
        outcomes: list[CaseOutcome] = []
        for index, case in enumerate(cases, start=1):
            outcome = await evaluate_case(case, agent, criteria, settings, red_flag_rules, second_agent)
            outcomes.append(outcome)
            history[case.case_id].append(outcome.predicted or "ERR")
            console.print(
                f"[run {run_index}/{repeat}] [{index:02d}/{len(cases)}] {case.case_id} {case.category}: "
                f"expected={case.expected_tier} final={outcome.predicted or 'ERR'} {outcome.verdict} ({outcome.seconds:.1f}s)"
            )
        exit_code = max(exit_code, report(console, outcomes, settings, case_set))
        records.extend(outcome_record(run_index, o) for o in outcomes)
        if json_out is not None:  # rewritten after every run so a stopped job keeps its results
            payload = {"case_set": case_set, "model": settings.model_name, "records": records}
            json_out.write_text(json.dumps(payload, indent=1), encoding="utf-8")
    if repeat > 1:
        unstable = {case_id: tiers for case_id, tiers in history.items() if len(set(tiers)) > 1}
        console.print(f"\n[bold]Run-to-run stability over {repeat} runs:[/bold] {len(history) - len(unstable)}/{len(history)} cases gave the same tier every time")
        for case_id, tiers in unstable.items():
            console.print(f"  {case_id}: {' '.join(tiers)}")
    return exit_code


def main() -> None:
    parser = argparse.ArgumentParser(description="Live evaluation on harder synthetic referrals.")
    parser.add_argument("--category", choices=CATEGORIES, default=None, help="Run a single category")
    parser.add_argument("--repeat", type=int, default=1, help="Repeat the suite to check stability")
    parser.add_argument("--set", dest="case_set", choices=("hard", "held-out", "held-out-2", "cardiology"), default="hard", help="Which case set to run")
    parser.add_argument("--json-out", type=Path, default=None, help="Write per-case results to this JSON file")
    args = parser.parse_args()
    raise SystemExit(asyncio.run(run(args.category, max(1, args.repeat), args.case_set, args.json_out)))


if __name__ == "__main__":
    main()
