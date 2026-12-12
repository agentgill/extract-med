"""Unit tests for Pydantic v2 clinical triage schemas and safety validators."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from referral_triage.schemas import (
    AuditLogEntry,
    ClinicalExtraction,
    ReferralTriageResult,
    SourceCitation,
    VitalSigns,
)


def _base_extraction(**kwargs) -> ClinicalExtraction:
    defaults = dict(
        patient_age=55,
        patient_sex="male",
        chief_complaint="Chronic knee osteoarthritis",
        history_of_present_illness="2-year history of mild bilateral knee stiffness.",
    )
    defaults.update(kwargs)
    return ClinicalExtraction(**defaults)


def test_low_confidence_enforces_human_review() -> None:
    result = ReferralTriageResult(
        referral_id="abc123456789_knee",
        extracted_data=_base_extraction(),
        priority_tier="P4",
        clinical_justification="Stable routine symptoms.",
        matched_criteria_rules=["P4_STABLE"],
        citations=[],
        confidence_score=0.72,
        requires_human_review=False,
    )
    assert result.requires_human_review is True
    assert any("Low model confidence" in r for r in result.review_reasons)


def test_p1_tier_always_enforces_human_review() -> None:
    result = ReferralTriageResult(
        referral_id="abc123456789_acs",
        extracted_data=_base_extraction(chief_complaint="Acute chest pain"),
        priority_tier="P1",
        clinical_justification="Suspected ACS.",
        matched_criteria_rules=["P1_CARDIO"],
        citations=[
            SourceCitation(
                claim="Acute chest pain",
                exact_quote="Crushing chest pain",
                source_section="History",
            )
        ],
        confidence_score=0.98,
        requires_human_review=False,
    )
    assert result.requires_human_review is True
    assert any("Emergency P1" in r for r in result.review_reasons)


def test_vital_signs_bounds_validation() -> None:
    valid = VitalSigns(heart_rate_bpm=78, spo2_percent=98.5, temperature_c=37.0)
    assert valid.spo2_percent == 98.5

    with pytest.raises(ValidationError):
        VitalSigns(spo2_percent=125.0)

    with pytest.raises(ValidationError):
        VitalSigns(heart_rate_bpm=5)


def test_audit_log_entry_uses_utc_timestamp() -> None:
    result = ReferralTriageResult(
        referral_id="abc123456789_ok",
        extracted_data=_base_extraction(),
        priority_tier="P4",
        clinical_justification="Routine follow-up.",
        confidence_score=0.95,
        requires_human_review=False,
    )
    entry = AuditLogEntry(
        referral_id=result.referral_id,
        source_filename="ok.pdf",
        sha256_hash="0" * 64,
        model_version="medgemma-2:e4b",
        criteria_version="2025.1.0",
        priority_tier="P4",
        requires_human_review=False,
        review_reasons=[],
        processing_duration_seconds=1.2,
        raw_result=result,
    )
    assert entry.timestamp.endswith("+00:00")


def test_confidence_floor_has_one_definition() -> None:
    from referral_triage.config import Settings
    from referral_triage.schemas import REVIEW_CONFIDENCE_FLOOR

    assert Settings().confidence_threshold == REVIEW_CONFIDENCE_FLOOR
