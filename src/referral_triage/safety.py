"""Deterministic clinical safety guardrails and programmatic citation verification."""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from referral_triage.schemas import (
    REVIEW_CONFIDENCE_FLOOR,
    ReferralPayload,
    ReferralTriageResult,
    SecondOpinion,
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


TIER_RANK = {"P1": 1, "P2": 2, "P3": 3, "P4": 4}

# Rule IDs the vital-sign guardrails append; they must exist in triage_criteria.yaml.
GUARDRAIL_RULE_IDS = frozenset({"P1_RESP", "P1_SEPSIS", "P1_CARDIO"})

_NEGATION_PATTERN = re.compile(
    r"\b(no|not|nil|none|denies|denied|deny|without|never|negative for|absence of|absent|free of|"
    r"rule out|ruled out|excluded?|unlikely)\b",
    re.IGNORECASE,
)
_CLAUSE_BOUNDARIES = ".;:!?\n"


@dataclass(frozen=True)
class RedFlagRule:
    """A deterministic phrase rule; see config/red_flags.yaml."""

    rule_id: str
    description: str
    minimum_tier: str
    related_rule: str
    patterns: tuple[re.Pattern[str], ...]
    requires_any: tuple[re.Pattern[str], ...] = ()


@dataclass(frozen=True)
class RedFlagMatch:
    rule: RedFlagRule
    phrase: str


def compile_red_flag_rules(raw_rules: Sequence[dict[str, Any]]) -> tuple[RedFlagRule, ...]:
    """Validate and compile red-flag definitions loaded from YAML."""
    compiled: list[RedFlagRule] = []
    for raw in raw_rules:
        rule_id = str(raw.get("id", "")).strip()
        minimum_tier = str(raw.get("minimum_tier", "")).strip()
        patterns = raw.get("patterns") or []
        if not rule_id or minimum_tier not in TIER_RANK or not patterns:
            raise ValueError(f"Invalid red-flag rule: {raw!r}")
        compiled.append(
            RedFlagRule(
                rule_id=rule_id,
                description=str(raw.get("description", rule_id)),
                minimum_tier=minimum_tier,
                related_rule=str(raw.get("related_rule", "")),
                patterns=tuple(re.compile(p, re.IGNORECASE) for p in patterns),
                requires_any=tuple(re.compile(p, re.IGNORECASE) for p in raw.get("requires_any") or []),
            )
        )
    return tuple(compiled)


def _is_negated(text: str, start: int) -> bool:
    """True if a negation word precedes position `start` within the same clause."""
    clause_start = max(text.rfind(boundary, 0, start) for boundary in _CLAUSE_BOUNDARIES) + 1
    return bool(_NEGATION_PATTERN.search(text[clause_start:start]))


def detect_red_flags(text: str, rules: Sequence[RedFlagRule]) -> list[RedFlagMatch]:
    """Return the first non-negated match for each red-flag rule found in `text`."""
    haystack = re.sub(r"[ \t\r\f\v]*\n[ \t\r\f\v]*", "\n", text)
    haystack = re.sub(r"[ \t]+", " ", haystack)
    matches: list[RedFlagMatch] = []
    for rule in rules:
        if rule.requires_any and not any(p.search(haystack) for p in rule.requires_any):
            continue
        found = None
        for pattern in rule.patterns:
            for m in pattern.finditer(haystack):
                if not _is_negated(haystack, m.start()):
                    found = m
                    break
            if found:
                break
        if found:
            matches.append(RedFlagMatch(rule=rule, phrase=" ".join(found.group(0).split())[:80]))
    return matches


def _extraction_text(decision: TriageDecision) -> str:
    """Model-extracted clinical text, used for red-flag checks when there is no source text."""
    ex = decision.extracted_data
    parts = [
        ex.chief_complaint,
        ex.history_of_present_illness,
        *ex.red_flag_symptoms,
        *ex.key_lab_or_imaging_findings,
        *(c.exact_quote for c in decision.citations),
    ]
    return ". ".join(part for part in parts if part)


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
    confidence_threshold: float = REVIEW_CONFIDENCE_FLOOR,
    red_flag_rules: Sequence[RedFlagRule] = (),
    second_opinion: SecondOpinion | None = None,
    second_opinion_failed: bool = False,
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

    # Deterministic red flags: never change the tier, only force review when the final
    # tier is less urgent than the matched rule's minimum.
    red_flag_source = payload.text_content if payload.text_content.strip() else _extraction_text(decision)
    for match in detect_red_flags(red_flag_source, red_flag_rules):
        if TIER_RANK[priority_tier] > TIER_RANK[match.rule.minimum_tier]:
            requires_human_review = True
            review_reasons.append(
                f"Red flag {match.rule.rule_id} ({match.rule.description}): \"{match.phrase}\" found, "
                f"but tier is {priority_tier}; expected {match.rule.minimum_tier} or more urgent"
            )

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

    # The second opinion never changes the tier; like a red flag it can only add review.
    if second_opinion is not None and TIER_RANK[second_opinion.priority_tier] < TIER_RANK[priority_tier]:
        requires_human_review = True
        review_reasons.append(
            f"Second opinion on objective findings suggested {second_opinion.priority_tier}, "
            f"more urgent than the assigned {priority_tier}"
        )
    if second_opinion_failed:
        requires_human_review = True
        review_reasons.append("Second opinion could not be completed")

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
        second_opinion=second_opinion,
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


def review_priority(result: ReferralTriageResult) -> str:
    """The more urgent of the assigned tier and the second-opinion tier.

    For ordering and display only: it tells a reviewer which referral to open first and
    never replaces `priority_tier`.
    """
    second = result.second_opinion
    if second is not None and TIER_RANK[second.priority_tier] < TIER_RANK[result.priority_tier]:
        return second.priority_tier
    return result.priority_tier
