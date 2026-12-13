"""End-to-end referral triage pipeline: hashing, parsing, inference, safety, routing, and logging."""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import shutil
import subprocess
import time
from datetime import UTC, datetime
from pathlib import Path

from pydantic_ai import Agent

from referral_triage.agent import (
    create_second_opinion_agent,
    create_triage_agent,
    run_triage_inference,
    try_second_opinion,
)
from referral_triage.config import Settings, criteria_rule_ids, load_red_flags, load_triage_criteria
from referral_triage.parsers import parse_document
from referral_triage.safety import (
    GUARDRAIL_RULE_IDS,
    apply_safety_checks,
    compile_red_flag_rules,
    review_priority,
)
from referral_triage.schemas import (
    AuditLogEntry,
    ReferralTriageResult,
    SecondOpinion,
    TriageDecision,
)
from referral_triage.store import StateStore, append_audit_log
from referral_triage.store import write_secure_text as _write_secure_text
from referral_triage.worklist import write_worklist

logger = logging.getLogger(__name__)


def describe_error(error: BaseException) -> str:
    """PHI-safe one-line error summary: exception type plus the first line of its message.

    Later lines of model-validation errors can echo referral content, so they are
    left to the 0600 `.error.json` sidecar and never logged or printed.
    """
    lines = str(error).strip().splitlines()
    first_line = lines[0][:200] if lines else ""
    return f"{type(error).__name__}: {first_line}" if first_line else type(error).__name__


def compute_sha256(file_path: Path) -> str:
    digest = hashlib.sha256()
    with file_path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_referral_id(sha256_hash: str, filename: str) -> str:
    stem = Path(filename).stem
    safe_stem = re.sub(r"[^A-Za-z0-9_-]+", "_", stem).strip("_")[:40] or "referral"
    return f"{sha256_hash[:12]}_{safe_stem}"


def _restrict_to_owner(path: Path) -> None:
    """Best-effort chmod 0600 for referral documents the pipeline has taken custody of."""
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


# An empty list means the model extracted nothing, not that the letter says there is nothing.
_NOT_EXTRACTED = "not extracted (check the letter)"


def render_markdown_summary(result: ReferralTriageResult) -> str:
    """Render a clinician-readable Markdown triage summary."""
    ex = result.extracted_data
    second = result.second_opinion
    # Display only: the stored tier is never changed here. When the second opinion is more
    # urgent, the reviewer sees that first instead of three sections down.
    priority = review_priority(result)
    if second is not None and priority != result.priority_tier:
        priority_line = (
            f"`{priority}` (second opinion is more urgent than the assigned tier; "
            f"most serious plausible cause: {second.worst_plausible_cause})"
        )
    else:
        priority_line = f"`{priority}`"
    lines = [
        f"# Referral Triage Summary: `{result.referral_id}`",
        "",
        f"- **Review Priority:** {priority_line}",
        f"- **Assigned Tier:** `{result.priority_tier}`",
        f"- **Second Opinion Tier:** {f'`{second.priority_tier}`' if second is not None else 'not available'}",
        f"- **Requires Human Review:** `{'YES' if result.requires_human_review else 'NO'}`",
        f"- **Matched Criteria Rules:** {', '.join(result.matched_criteria_rules) or 'None'}",
        "",
        "## Clinical Justification",
        result.clinical_justification,
        "",
    ]
    if result.review_reasons:
        lines.append("## Human Review Triggers")
        for reason in result.review_reasons:
            lines.append(f"- {reason}")
        lines.append("")

    if second is not None:
        lines.append("## Second Opinion (objective findings only)")
        lines.append(f"- **Tier:** `{second.priority_tier}`")
        lines.append(f"- **Most serious plausible cause:** {second.worst_plausible_cause}")
        lines.append("- **Findings it relied on:**")
        lines.extend(f"  - {finding}" for finding in second.objective_findings)
        lines.append("")

    if result.safety_overrides:
        lines.append("## Deterministic Safety Overrides")
        for override in result.safety_overrides:
            lines.append(f"- {override}")
        lines.append("")

    lines.extend(
        [
            "## Extracted Clinical Summary",
            f"- **Age / Sex:** {ex.patient_age if ex.patient_age is not None else 'not extracted'} / {ex.patient_sex or 'not extracted'}",
            f"- **Chief Complaint:** {ex.chief_complaint}",
            f"- **HPI:** {ex.history_of_present_illness}",
            f"- **Red Flags Listed by Model:** {', '.join(ex.red_flag_symptoms) or _NOT_EXTRACTED}",
            f"- **Medications:** {', '.join(ex.current_medications) or _NOT_EXTRACTED}",
            f"- **Allergies:** {', '.join(ex.allergies) or _NOT_EXTRACTED}",
            f"- **Key Labs / Imaging:** {', '.join(ex.key_lab_or_imaging_findings) or _NOT_EXTRACTED}",
            "",
        ]
    )

    if ex.vital_signs is not None:
        v = ex.vital_signs
        lines.append("## Vital Signs")
        if v.heart_rate_bpm is not None:
            lines.append(f"- HR: {v.heart_rate_bpm} bpm")
        if v.blood_pressure_systolic is not None or v.blood_pressure_diastolic is not None:
            lines.append(f"- BP: {v.blood_pressure_systolic or '?'} / {v.blood_pressure_diastolic or '?'} mmHg")
        if v.respiratory_rate_bpm is not None:
            lines.append(f"- RR: {v.respiratory_rate_bpm} /min")
        if v.spo2_percent is not None:
            lines.append(f"- SpO2: {v.spo2_percent}%")
        if v.temperature_c is not None:
            lines.append(f"- Temp: {v.temperature_c} °C")
        lines.append("")

    lines.append("## Source Citations")
    if not result.citations:
        lines.append("- *(No citations extracted)*")
    else:
        for idx, c in enumerate(result.citations, start=1):
            status = (
                "VERIFIED"
                if c.verified is True
                else "UNVERIFIED"
                if c.verified is False
                else "VISUAL/UNCHECKED"
            )
            page_info = f" (p.{c.page_number})" if c.page_number else ""
            claim = f"{c.claim} — " if c.claim else ""
            lines.append(f"{idx}. **[{status}]** {claim}*{c.source_section}{page_info}*: \"{c.exact_quote}\"")

    lines.extend(
        [
            "",
            "## Model Self-Report",
            f"- Confidence stated by the model: {result.confidence_score:.2f}. "
            "In testing this stayed between 0.85 and 1.00 on wrong answers too, so it is not evidence that the tier is right.",
            "",
            "---",
            "*Decision-support heuristic only. Requires clinician verification prior to any clinical or scheduling action.*",
            "",
        ]
    )
    return "\n".join(lines)


def emit_phi_free_notification(result: ReferralTriageResult) -> None:
    """Emit a PHI-free macOS local notification (no patient details, only ID and tier)."""
    message = (
        f"Referral {result.referral_id} classified as {result.priority_tier} "
        f"(human review required)."
    )
    script = f'display notification "{message}" with title "Referral Triage Alert"'
    try:
        subprocess.run(["osascript", "-e", script], check=False, capture_output=True)
    except OSError:
        pass


class ReferralPipeline:
    """Orchestrates end-to-end referral processing."""

    def __init__(
        self,
        settings: Settings | None = None,
        agent: Agent[None, TriageDecision] | None = None,
        second_opinion_agent: Agent[None, SecondOpinion] | None = None,
    ) -> None:
        self.settings = settings or Settings()
        self.settings.ensure_directories()
        self.criteria = load_triage_criteria(self.settings.config_path)
        self.red_flag_rules = compile_red_flag_rules(load_red_flags(self.settings.red_flags_path))
        if not self.red_flag_rules:
            logger.warning("No red-flag rules loaded from %s; red-flag checks are disabled", self.settings.red_flags_path)
        self._validate_rule_ids()
        self.store = StateStore(self.settings.state_db_path)
        self.agent = agent if agent is not None else create_triage_agent(self.settings)
        self.second_opinion_agent = second_opinion_agent
        if self.second_opinion_agent is None and self.settings.enable_second_opinion:
            self.second_opinion_agent = create_second_opinion_agent(self.settings)
        # Set when the most recent process_file call failed; None after success or a duplicate skip.
        self.last_error: Exception | None = None

    def _validate_rule_ids(self) -> None:
        """Fail fast if code or red-flag config refers to a rule_id the criteria do not define."""
        known = criteria_rule_ids(self.criteria)
        referenced = set(GUARDRAIL_RULE_IDS) | {r.related_rule for r in self.red_flag_rules if r.related_rule}
        missing = sorted(referenced - known)
        if missing:
            raise ValueError(
                f"Rule IDs referenced by safety guardrails or red flags are missing from {self.settings.config_path}: {missing}"
            )

    def _move_to_failed(
        self,
        working_path: Path,
        sha256_hash: str,
        error: Exception,
    ) -> None:
        dest = self.settings.failed_dir / working_path.name
        if working_path.exists():
            shutil.move(str(working_path), str(dest))
            _restrict_to_owner(dest)
        sidecar = dest.with_suffix(dest.suffix + ".error.json")
        payload = {
            "timestamp": datetime.now(UTC).isoformat(),
            "source_filename": working_path.name,
            "sha256_hash": sha256_hash,
            "error_type": type(error).__name__,
            "error_message": str(error),
        }
        _write_secure_text(sidecar, json.dumps(payload, indent=2))
        self.store.record_failure(sha256_hash, working_path.name)

    async def process_file(
        self,
        file_path: Path,
        move_source: bool = True,
    ) -> ReferralTriageResult | None:
        """Process a single referral file end-to-end.

        Returns ReferralTriageResult on success, or None if duplicate or failed.
        """
        started = time.perf_counter()
        self.last_error = None
        if not file_path.exists():
            return None

        sha256_hash = compute_sha256(file_path)
        if self.store.is_duplicate(sha256_hash):
            if move_source and file_path.parent != self.settings.duplicates_dir:
                dup_dest = self.settings.duplicates_dir / f"{sha256_hash[:8]}_{file_path.name}"
                shutil.move(str(file_path), str(dup_dest))
                _restrict_to_owner(dup_dest)
            logger.info("Skipped duplicate of an already processed referral: %s", file_path.name)
            return None

        if move_source and file_path.parent != self.settings.processing_dir:
            working_path = self.settings.processing_dir / file_path.name
            shutil.move(str(file_path), str(working_path))
            _restrict_to_owner(working_path)
        else:
            working_path = file_path

        referral_id = build_referral_id(sha256_hash, working_path.name)

        try:
            payload = await parse_document(working_path, self.settings)
            decision = await run_triage_inference(
                payload=payload,
                criteria=self.criteria,
                settings=self.settings,
                agent=self.agent,
            )
            second_opinion, second_opinion_failed = await try_second_opinion(
                payload, self.criteria, self.settings, agent=self.second_opinion_agent
            )
            result = apply_safety_checks(
                decision=decision,
                payload=payload,
                referral_id=referral_id,
                confidence_threshold=self.settings.confidence_threshold,
                red_flag_rules=self.red_flag_rules,
                second_opinion=second_opinion,
                second_opinion_failed=second_opinion_failed,
            )
        except Exception as exc:
            self.last_error = exc
            logger.warning(
                "Failed to process %s (%s)%s",
                working_path.name,
                describe_error(exc),
                "; moved to io/review_queue/failed/" if move_source else "",
            )
            if move_source:
                self._move_to_failed(working_path, sha256_hash, exc)
            else:
                self.store.record_failure(sha256_hash, working_path.name)
            return None

        tier_dir = self.settings.output_dir / result.priority_tier
        tier_dir.mkdir(parents=True, exist_ok=True)

        json_out = tier_dir / f"{referral_id}.triage.json"
        md_out = tier_dir / f"{referral_id}.summary.md"
        _write_secure_text(json_out, result.model_dump_json(indent=2))
        _write_secure_text(md_out, render_markdown_summary(result))

        if result.requires_human_review:
            review_copy = self.settings.review_queue_dir / f"{referral_id}_{working_path.name}"
            shutil.copy2(str(working_path), str(review_copy))
            _restrict_to_owner(review_copy)
            if self.settings.enable_macos_notifications:
                emit_phi_free_notification(result)

        if move_source and working_path.parent == self.settings.processing_dir:
            archive_copy = tier_dir / f"{referral_id}_{working_path.name}"
            shutil.move(str(working_path), str(archive_copy))
            _restrict_to_owner(archive_copy)

        duration = round(time.perf_counter() - started, 3)
        entry = AuditLogEntry(
            referral_id=referral_id,
            source_filename=working_path.name,
            sha256_hash=sha256_hash,
            model_version=self.settings.model_name,
            criteria_version=str(self.criteria.get("version", "unknown")),
            priority_tier=result.priority_tier,
            requires_human_review=result.requires_human_review,
            review_reasons=result.review_reasons,
            processing_duration_seconds=duration,
            raw_result=result,
        )
        append_audit_log(self.settings.audit_log_path, entry)
        self.store.record_completion(
            sha256_hash=sha256_hash,
            referral_id=referral_id,
            source_filename=working_path.name,
            priority_tier=result.priority_tier,
            requires_human_review=result.requires_human_review,
        )
        self._refresh_worklist()
        return result

    def _refresh_worklist(self) -> None:
        """Rebuild the reviewer worklist; a failure here must not fail the referral."""
        try:
            write_worklist(self.settings)
        except Exception as exc:
            logger.warning("Could not refresh the worklist (%s)", type(exc).__name__)
