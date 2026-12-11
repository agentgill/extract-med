"""Deterministic clinical safety guardrails and programmatic citation verification."""

from __future__ import annotations

import re

from referral_triage.schemas import (
    ReferralPayload,
    ReferralTriageResult,
    TriageDecision,
)


PROMPT_DELIMITER_TAGS = ("REFERRAL_DOCUMENT", "REFERRAL_METADATA", "TRIAGE_CRITERIA")
_PROMPT_DELIMITER_PATTERN = re.compile(
    r"<\s*/?\s*(?:" + "|".join(PROMPT_DELIMITER_TAGS) + r")\b[^>]*>",
    re.IGNORECASE,
)


def contains_prompt_delimiters(text: str) -> bool:
    """True if untrusted text contains the markup the prompt uses to fence it."""
    return bool(_PROMPT_DELIMITER_PATTERN.search(text))


def neutralize_prompt_delimiters(text: str) -> str:
    """Replace prompt-fence markup in untrusted text so it cannot close the fence early."""
    return _PROMPT_DELIMITER_PATTERN.sub("[prompt-delimiter markup removed]", text)


def _normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().casefold()


def verify_citations(
    result: ReferralTriageResult,
    payload: ReferralPayload,
) -> tuple[int, int]:
    """Programmatically verify that each exact_quote appears in source text.

    Returns (verified_count, unverified_count).
    For vision-only payloads (no extracted text), citations remain unverified (None)
    and vision-only review is triggered separately.
    """
    if not payload.text_content.strip():
        return 0, 0

    normalized_source = _normalize_whitespace(payload.text_content)
    verified_count = 0
    unverified_count = 0

    for citation in result.citations:
        normalized_quote = _normalize_whitespace(citation.exact_quote)
        if normalized_quote and normalized_quote in normalized_source:
            citation.verified = True
            verified_count += 1
        else:
            citation.verified = False
            unverified_count += 1

    return verified_count, unverified_count


def apply_safety_checks(
    decision: TriageDecision,
    payload: ReferralPayload,
    referral_id: str,
    confidence_threshold: float = 0.85,
) -> ReferralTriageResult:
    """Assemble ReferralTriageResult and apply deterministic clinical safety overrides."""
    overrides: list[str] = []
    review_reasons = list(decision.review_reasons)
    priority_tier = decision.priority_tier
    requires_human_review = decision.requires_human_review
    matched_rules = list(decision.matched_criteria_rules)

    vitals = decision.extracted_data.vital_signs
    if vitals is not None:
        if vitals.spo2_percent is not None and vitals.spo2_percent < 90.0:
            if priority_tier != "P1":
                overrides.append(
                    f"Escalated {priority_tier} -> P1: SpO2 {vitals.spo2_percent}% < 90%"
                )
                priority_tier = "P1"
            if "P1_RESP" not in matched_rules:
                matched_rules.append("P1_RESP")

        if vitals.blood_pressure_systolic is not None and vitals.blood_pressure_systolic < 90:
            if priority_tier != "P1":
                overrides.append(
                    f"Escalated {priority_tier} -> P1: Hypotension (SBP {vitals.blood_pressure_systolic} mmHg < 90)"
                )
                priority_tier = "P1"
            if "P1_SEPSIS" not in matched_rules:
                matched_rules.append("P1_SEPSIS")

        if vitals.heart_rate_bpm is not None and (
            vitals.heart_rate_bpm > 140 or vitals.heart_rate_bpm < 40
        ):
            if priority_tier != "P1":
                overrides.append(
                    f"Escalated {priority_tier} -> P1: Critical heart rate ({vitals.heart_rate_bpm} bpm)"
                )
                priority_tier = "P1"
            if "P1_CARDIO" not in matched_rules:
                matched_rules.append("P1_CARDIO")

        if vitals.respiratory_rate_bpm is not None and vitals.respiratory_rate_bpm > 30:
            if priority_tier != "P1":
                overrides.append(
                    f"Escalated {priority_tier} -> P1: Severe tachypnea (RR {vitals.respiratory_rate_bpm}/min)"
                )
                priority_tier = "P1"
            if "P1_RESP" not in matched_rules:
                matched_rules.append("P1_RESP")

    if payload.truncated:
        requires_human_review = True
        review_reasons.append("Source document exceeded page/character cap and was truncated")

    if contains_prompt_delimiters(payload.text_content) or contains_prompt_delimiters(payload.source_filename):
        requires_human_review = True
        review_reasons.append("Referral contains prompt-delimiter markup (possible prompt injection)")

    if not payload.text_content.strip() and payload.image_buffers:
        requires_human_review = True
        review_reasons.append("Vision-only referral without selectable text requires clinician verification")

    if decision.confidence_score < confidence_threshold:
        requires_human_review = True
        review_reasons.append(
            f"Low model confidence ({decision.confidence_score:.2f} < {confidence_threshold:.2f})"
        )

    if overrides:
        requires_human_review = True
        review_reasons.extend(overrides)

    result = ReferralTriageResult(
        referral_id=referral_id,
        extracted_data=decision.extracted_data,
        priority_tier=priority_tier,
        clinical_justification=decision.clinical_justification,
        matched_criteria_rules=matched_rules,
        citations=[c.model_copy() for c in decision.citations],
        confidence_score=decision.confidence_score,
        requires_human_review=requires_human_review,
        review_reasons=_dedupe_preserve_order(review_reasons),
        safety_overrides=overrides,
    )

    verified_count, unverified_count = verify_citations(result, payload)
    if payload.text_content.strip():
        if not result.citations:
            result.requires_human_review = True
            result.review_reasons = _dedupe_preserve_order(
                result.review_reasons + ["No source citations provided for text referral"]
            )
        elif unverified_count > 0:
            result.requires_human_review = True
            result.review_reasons = _dedupe_preserve_order(
                result.review_reasons
                + [
                    f"{unverified_count} of {verified_count + unverified_count} citation(s) failed verbatim source verification"
                ]
            )

    return result


def _dedupe_preserve_order(items: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out
