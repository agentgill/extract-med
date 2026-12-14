"""End-to-end pipeline integration tests using Pydantic AI FunctionModel (offline)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage, ModelResponse, ToolCallPart
from pydantic_ai.models.function import AgentInfo, FunctionModel

from referral_triage.config import Settings
from referral_triage.pipeline import ReferralPipeline, describe_error
from referral_triage.schemas import (
    ClinicalExtraction,
    SourceCitation,
    TriageDecision,
    VitalSigns,
)


def _make_stub_agent(decision: TriageDecision) -> Agent[None, TriageDecision]:
    """Create a deterministic offline Pydantic AI Agent returning `decision`."""

    def respond(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        tool_name = info.output_tools[0].name if info.output_tools else "final_result"
        return ModelResponse(
            parts=[
                ToolCallPart(
                    tool_name=tool_name,
                    args=decision.model_dump(mode="json"),
                )
            ]
        )

    return Agent(model=FunctionModel(respond), output_type=TriageDecision)


async def test_pipeline_routes_p1_to_output_and_review_queue(
    p1_pdf_path: Path,
    isolated_settings: Settings,
) -> None:
    inbound_copy = isolated_settings.inbound_dir / p1_pdf_path.name
    shutil.copy2(p1_pdf_path, inbound_copy)

    decision = TriageDecision(
        extracted_data=ClinicalExtraction(
            patient_age=68,
            patient_sex="male",
            chief_complaint="Crushing substernal chest pain",
            history_of_present_illness="2 hours of substernal chest pressure with diaphoresis.",
            red_flag_symptoms=["Substernal chest pain", "Diaphoresis", "ST elevation"],
            vital_signs=VitalSigns(
                blood_pressure_systolic=86,
                blood_pressure_diastolic=54,
                heart_rate_bpm=118,
                respiratory_rate_bpm=24,
                spo2_percent=91.0,
                temperature_c=36.9,
            ),
            key_lab_or_imaging_findings=["2mm ST-segment elevation in leads V2-V4"],
        ),
        priority_tier="P1",
        clinical_justification="Acute coronary syndrome with hypotension and ST elevation.",
        matched_criteria_rules=["P1_CARDIO"],
        citations=[
            SourceCitation(
                claim="Acute chest pain with diaphoresis",
                exact_quote="Crushing substernal chest pain radiating to left arm for 2 hours",
                source_section="Chief Complaint",
            )
        ],
        confidence_score=0.97,
        requires_human_review=True,
        review_reasons=["Suspected STEMI"],
    )

    pipeline = ReferralPipeline(settings=isolated_settings, agent=_make_stub_agent(decision))
    result = await pipeline.process_file(inbound_copy, move_source=True)

    assert result is not None
    assert result.priority_tier == "P1"
    assert result.requires_human_review is True
    assert result.citations[0].verified is True

    # Outputs created in output/P1/ and copied to review_queue/
    assert (isolated_settings.output_dir / "P1" / f"{result.referral_id}.triage.json").exists()
    assert (isolated_settings.output_dir / "P1" / f"{result.referral_id}.summary.md").exists()
    assert (isolated_settings.review_queue_dir / f"{result.referral_id}_{p1_pdf_path.name}").exists()
    worklist = isolated_settings.worklist_path.read_text(encoding="utf-8")
    assert result.referral_id in worklist and "Review needed" in worklist
    assert isolated_settings.audit_log_path.exists()

    audit_lines = isolated_settings.audit_log_path.read_text(encoding="utf-8").strip().splitlines()
    assert len(audit_lines) == 1
    assert json.loads(audit_lines[0])["priority_tier"] == "P1"

    # Second drop of the same file must be routed to review_queue/duplicates/
    dup_copy = isolated_settings.inbound_dir / "duplicate_p1.pdf"
    shutil.copy2(p1_pdf_path, dup_copy)
    custody_files = [
        *(isolated_settings.output_dir / "P1").iterdir(),
        *(f for f in isolated_settings.review_queue_dir.iterdir() if f.is_file()),
    ]
    assert custody_files
    assert all((f.stat().st_mode & 0o777) == 0o600 for f in custody_files)

    dup_result = await pipeline.process_file(dup_copy, move_source=True)
    assert dup_result is None
    assert len(list(isolated_settings.duplicates_dir.iterdir())) == 1


async def test_pipeline_routes_corrupt_file_to_failed_dlq(
    isolated_settings: Settings,
) -> None:
    corrupt = isolated_settings.inbound_dir / "broken.xml"
    corrupt.write_text("<ClinicalDocument><broken>", encoding="utf-8")

    dummy_decision = TriageDecision(
        extracted_data=ClinicalExtraction(
            chief_complaint="n/a",
            history_of_present_illness="n/a",
        ),
        priority_tier="P4",
        clinical_justification="n/a",
        confidence_score=0.9,
    )
    pipeline = ReferralPipeline(settings=isolated_settings, agent=_make_stub_agent(dummy_decision))
    result = await pipeline.process_file(corrupt, move_source=True)

    assert result is None
    assert (isolated_settings.failed_dir / "broken.xml").exists()
    assert (isolated_settings.failed_dir / "broken.xml.error.json").exists()
    assert pipeline.last_error is not None
    assert type(pipeline.last_error).__name__ == "DocumentParsingError"


async def test_pipeline_keep_source_failure_exposes_error_and_leaves_file(
    isolated_settings: Settings,
    tmp_path: Path,
) -> None:
    corrupt = tmp_path / "broken.pdf"
    corrupt.write_text("not a real document", encoding="utf-8")

    dummy_decision = TriageDecision(
        extracted_data=ClinicalExtraction(
            chief_complaint="n/a",
            history_of_present_illness="n/a",
        ),
        priority_tier="P4",
        clinical_justification="n/a",
        confidence_score=0.9,
    )
    pipeline = ReferralPipeline(settings=isolated_settings, agent=_make_stub_agent(dummy_decision))
    result = await pipeline.process_file(corrupt, move_source=False)

    assert result is None
    assert corrupt.exists()
    assert describe_error(pipeline.last_error).startswith("DocumentParsingError: ")


def test_describe_error_keeps_only_first_line() -> None:
    error = ValueError("1 validation error for TriageDecision\n  input_value='patient detail'")
    assert describe_error(error) == "ValueError: 1 validation error for TriageDecision"
    assert describe_error(TimeoutError()) == "TimeoutError"


def _routine_decision(quote: str) -> TriageDecision:
    return TriageDecision(
        extracted_data=ClinicalExtraction(
            chief_complaint="Knee osteoarthritis",
            history_of_present_illness="Long-standing stable knee pain.",
        ),
        priority_tier="P4",
        clinical_justification="Stable long-standing symptoms.",
        confidence_score=0.95,
        matched_criteria_rules=["P4_STABLE"],
        citations=[SourceCitation(source_section="History", exact_quote=quote)],
    )


async def test_pipeline_second_opinion_disagreement_sends_to_review(
    p4_pdf_path: Path,
    isolated_settings: Settings,
) -> None:
    from dataclasses import replace

    from referral_triage.parsers import parse_document
    from referral_triage.schemas import SecondOpinion

    settings = replace(isolated_settings, enable_second_opinion=True)
    quote = " ".join((await parse_document(p4_pdf_path, settings)).text_content.split()[:4])
    opinion = SecondOpinion(objective_findings=["x"], worst_plausible_cause="y", priority_tier="P2")

    def respond(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        return ModelResponse(parts=[ToolCallPart(tool_name=info.output_tools[0].name, args=opinion.model_dump(mode="json"))])

    pipeline = ReferralPipeline(
        settings=settings,
        agent=_make_stub_agent(_routine_decision(quote)),
        second_opinion_agent=Agent(model=FunctionModel(respond), output_type=SecondOpinion),
    )
    result = await pipeline.process_file(p4_pdf_path, move_source=False)

    assert result is not None
    assert result.priority_tier == "P4"
    assert result.requires_human_review is True
    assert any("Second opinion" in r for r in result.review_reasons)
    assert "Second Opinion" in (settings.output_dir / "P4" / f"{result.referral_id}.summary.md").read_text()


async def test_pipeline_second_opinion_failure_sends_to_review_not_failed(
    p4_pdf_path: Path,
    isolated_settings: Settings,
) -> None:
    from dataclasses import replace

    from referral_triage.parsers import parse_document
    from referral_triage.schemas import SecondOpinion

    settings = replace(isolated_settings, enable_second_opinion=True)
    quote = " ".join((await parse_document(p4_pdf_path, settings)).text_content.split()[:4])

    def explode(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        raise RuntimeError("model unavailable")

    pipeline = ReferralPipeline(
        settings=settings,
        agent=_make_stub_agent(_routine_decision(quote)),
        second_opinion_agent=Agent(model=FunctionModel(explode), output_type=SecondOpinion),
    )
    result = await pipeline.process_file(p4_pdf_path, move_source=False)

    assert result is not None
    assert result.second_opinion is None
    assert "Second opinion could not be completed" in result.review_reasons


def _flaky_agent(decision: TriageDecision, failures: list[Exception]) -> tuple[Agent[None, TriageDecision], list[int]]:
    """Stub agent that raises each queued error once, then returns `decision`."""
    calls = [0]

    def respond(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        calls[0] += 1
        if failures:
            raise failures.pop(0)
        return ModelResponse(parts=[ToolCallPart(tool_name=info.output_tools[0].name, args=decision.model_dump(mode="json"))])

    return Agent(model=FunctionModel(respond), output_type=TriageDecision), calls


async def _first_words(path: Path, settings: Settings) -> str:
    from referral_triage.parsers import parse_document

    return " ".join((await parse_document(path, settings)).text_content.split()[:4])


async def test_pipeline_retries_when_model_runtime_restarts(p4_pdf_path: Path, isolated_settings: Settings) -> None:
    from pydantic_ai.exceptions import ModelConnectionError, ModelHTTPError

    decision = _routine_decision(await _first_words(p4_pdf_path, isolated_settings))
    agent, calls = _flaky_agent(
        decision,
        [ModelHTTPError(500, "stub"), ModelConnectionError("stub", "Connection error.")],
    )
    pipeline = ReferralPipeline(settings=isolated_settings, agent=agent)
    result = await pipeline.process_file(p4_pdf_path, move_source=False)

    assert result is not None
    assert result.priority_tier == "P4"
    assert calls[0] == 3


async def test_pipeline_gives_up_after_connection_retries(p4_pdf_path: Path, isolated_settings: Settings) -> None:
    from pydantic_ai.exceptions import ModelConnectionError

    decision = _routine_decision(await _first_words(p4_pdf_path, isolated_settings))
    agent, calls = _flaky_agent(decision, [ModelConnectionError("stub", "Connection error.") for _ in range(5)])
    pipeline = ReferralPipeline(settings=isolated_settings, agent=agent)

    assert await pipeline.process_file(p4_pdf_path, move_source=False) is None
    assert isinstance(pipeline.last_error, ModelConnectionError)
    assert calls[0] == 1 + isolated_settings.llm_connection_retries


async def test_pipeline_does_not_retry_client_errors(p4_pdf_path: Path, isolated_settings: Settings) -> None:
    from pydantic_ai.exceptions import ModelHTTPError

    decision = _routine_decision(await _first_words(p4_pdf_path, isolated_settings))
    agent, calls = _flaky_agent(decision, [ModelHTTPError(404, "stub")])
    pipeline = ReferralPipeline(settings=isolated_settings, agent=agent)

    assert await pipeline.process_file(p4_pdf_path, move_source=False) is None
    assert calls[0] == 1


def _summary_result(tier: str, second_tier: str | None):
    from referral_triage.safety import apply_safety_checks
    from referral_triage.schemas import ReferralPayload, SecondOpinion

    payload = ReferralPayload(
        source_path=Path("r.pdf"), source_filename="r.pdf", detected_format="pdf", text_content="Firm swelling in the left flank."
    )
    decision = TriageDecision(
        extracted_data=ClinicalExtraction(chief_complaint="Constipation", history_of_present_illness="Three weeks."),
        priority_tier=tier,
        clinical_justification="Moderate symptoms.",
        confidence_score=0.9,
        citations=[SourceCitation(source_section="Examination", exact_quote="Firm swelling in the left flank.")],
    )
    second = None
    if second_tier is not None:
        second = SecondOpinion(
            objective_findings=["firm flank swelling", "blood 2+ on dipstick"],
            worst_plausible_cause="Renal malignancy",
            priority_tier=second_tier,
        )
    return apply_safety_checks(decision, payload, "ref", second_opinion=second)


def test_summary_leads_with_more_urgent_second_opinion() -> None:
    from referral_triage.pipeline import render_markdown_summary

    result = _summary_result("P3", "P2")
    text = render_markdown_summary(result)
    header = text.split("## Clinical Justification")[0]

    assert result.priority_tier == "P3"  # display only, the stored tier is untouched
    assert "**Review Priority:** `P2`" in header and "Renal malignancy" in header
    assert "**Assigned Tier:** `P3`" in header
    assert "Confidence" not in header
    assert "  - blood 2+ on dipstick" in text
    assert "None identified" not in text and "None listed" not in text and "Cited finding" not in text
    assert "not extracted (check the letter)" in text


def test_summary_review_priority_matches_tier_when_second_opinion_agrees_or_is_absent() -> None:
    from referral_triage.pipeline import render_markdown_summary

    for second_tier in ("P3", "P4", None):
        header = render_markdown_summary(_summary_result("P3", second_tier)).split("## Clinical Justification")[0]
        assert "**Review Priority:** `P3`\n" in header


def test_custom_criteria_file_replaces_the_default(isolated_settings: Settings, tmp_path: Path) -> None:
    import dataclasses

    import yaml

    criteria = yaml.safe_load(isolated_settings.config_path.read_text(encoding="utf-8"))
    criteria["version"] = "site-specific-1"
    custom = tmp_path / "elsewhere" / "site_criteria.yaml"
    custom.parent.mkdir()
    custom.write_text(yaml.safe_dump(criteria), encoding="utf-8")
    settings = dataclasses.replace(isolated_settings, criteria_path=custom)

    assert settings.config_path == custom
    pipeline = ReferralPipeline(settings=settings, agent=_make_stub_agent(_routine_decision("stable")))
    assert pipeline.criteria["version"] == "site-specific-1"


def test_custom_criteria_missing_safety_rule_ids_is_rejected(isolated_settings: Settings, tmp_path: Path) -> None:
    import dataclasses

    import pytest
    import yaml

    criteria = yaml.safe_load(isolated_settings.config_path.read_text(encoding="utf-8"))
    criteria["rules"]["P1"]["triggers"] = [t for t in criteria["rules"]["P1"]["triggers"] if t["rule_id"] != "P1_RESP"]
    custom = tmp_path / "site_criteria.yaml"
    custom.write_text(yaml.safe_dump(criteria), encoding="utf-8")
    settings = dataclasses.replace(isolated_settings, criteria_path=custom)

    with pytest.raises(ValueError, match="P1_RESP"):
        ReferralPipeline(settings=settings, agent=_make_stub_agent(_routine_decision("stable")))


def test_criteria_path_comes_from_environment(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.delenv("REFERRAL_CRITERIA", raising=False)
    assert Settings(base_dir=tmp_path).config_path == tmp_path / "config" / "triage_criteria.yaml"
    monkeypatch.setenv("REFERRAL_CRITERIA", str(tmp_path / "site.yaml"))
    assert Settings(base_dir=tmp_path).config_path == tmp_path / "site.yaml"


def test_cli_rejects_a_missing_criteria_file(tmp_path: Path, capsys) -> None:
    import pytest

    from referral_triage.main import cli

    with pytest.raises(SystemExit) as excinfo:
        cli(["--base-dir", str(tmp_path), "--criteria", str(tmp_path / "nope.yaml"), "health"])
    assert excinfo.value.code == 2
    assert "triage criteria file not found" in capsys.readouterr().err


def test_custom_red_flag_file_replaces_the_default(isolated_settings: Settings, tmp_path: Path) -> None:
    import dataclasses

    assert ReferralPipeline(settings=isolated_settings, agent=_make_stub_agent(_routine_decision("stable"))).red_flag_rules
    empty = tmp_path / "no_red_flags.yaml"
    empty.write_text('version: "none"\nred_flags: []\n', encoding="utf-8")
    settings = dataclasses.replace(isolated_settings, red_flags_file=empty)

    assert settings.red_flags_path == empty
    pipeline = ReferralPipeline(settings=settings, agent=_make_stub_agent(_routine_decision("stable")))
    assert not pipeline.red_flag_rules


def test_specialty_criteria_need_only_guardrail_rule_ids_without_red_flags(isolated_settings: Settings, tmp_path: Path) -> None:
    import dataclasses

    import pytest
    import yaml

    criteria = yaml.safe_load(isolated_settings.config_path.read_text(encoding="utf-8"))
    for tier in criteria["rules"].values():
        tier["triggers"] = [t for t in tier["triggers"] if t["rule_id"] in {"P1_CARDIO", "P1_RESP", "P1_SEPSIS"}]
    custom = tmp_path / "site_criteria.yaml"
    custom.write_text(yaml.safe_dump(criteria), encoding="utf-8")
    empty = tmp_path / "no_red_flags.yaml"
    empty.write_text('version: "none"\nred_flags: []\n', encoding="utf-8")

    with pytest.raises(ValueError, match="P2_ONCO"):
        ReferralPipeline(settings=dataclasses.replace(isolated_settings, criteria_path=custom), agent=_make_stub_agent(_routine_decision("stable")))
    ReferralPipeline(
        settings=dataclasses.replace(isolated_settings, criteria_path=custom, red_flags_file=empty),
        agent=_make_stub_agent(_routine_decision("stable")),
    )


def test_shipped_example_red_flag_file_is_valid_and_empty() -> None:
    from referral_triage.config import load_red_flags

    assert load_red_flags(Path(__file__).resolve().parent.parent / "config" / "examples" / "no_red_flags.yaml") == []
