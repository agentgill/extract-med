"""Reviewer worklist page: ordering, escaping, permissions and pipeline integration."""

from __future__ import annotations

import stat
from pathlib import Path

from referral_triage.config import Settings
from referral_triage.safety import apply_safety_checks, review_priority
from referral_triage.schemas import (
    ClinicalExtraction,
    ReferralPayload,
    SecondOpinion,
    SourceCitation,
    TriageDecision,
)
from referral_triage.worklist import load_entries, render_worklist_html, write_worklist

QUOTE = "Firm swelling in the left flank."


def _store(settings: Settings, referral_id: str, tier: str, second_tier: str | None, complaint: str = "Knee pain") -> None:
    payload = ReferralPayload(source_path=Path("r.pdf"), source_filename="r.pdf", detected_format="pdf", text_content=QUOTE)
    decision = TriageDecision(
        extracted_data=ClinicalExtraction(chief_complaint=complaint, history_of_present_illness="h"),
        priority_tier=tier,
        clinical_justification="j",
        confidence_score=0.95,
        citations=[SourceCitation(source_section="Examination", exact_quote=QUOTE)],
    )
    second = None
    if second_tier is not None:
        second = SecondOpinion(objective_findings=["flank swelling"], worst_plausible_cause="Renal tumour", priority_tier=second_tier)
    result = apply_safety_checks(decision, payload, referral_id, second_opinion=second)
    tier_dir = settings.output_dir / result.priority_tier
    (tier_dir / f"{referral_id}.triage.json").write_text(result.model_dump_json(), encoding="utf-8")
    (tier_dir / f"{referral_id}.summary.md").write_text("summary", encoding="utf-8")


def test_review_priority_is_the_more_urgent_tier(isolated_settings: Settings) -> None:
    _store(isolated_settings, "a", "P3", "P2")
    _store(isolated_settings, "b", "P3", "P4")
    by_id = {e.result.referral_id: e for e in load_entries(isolated_settings)}
    assert review_priority(by_id["a"].result) == "P2" and by_id["a"].result.priority_tier == "P3"
    assert review_priority(by_id["b"].result) == "P3"


def test_worklist_orders_by_review_priority_then_review_flag(isolated_settings: Settings) -> None:
    _store(isolated_settings, "routine", "P4", "P4")
    _store(isolated_settings, "agreed_p3", "P3", "P3")
    _store(isolated_settings, "disputed_p3", "P3", "P2")  # second opinion lifts it above a plain P3
    _store(isolated_settings, "emergency", "P1", "P1")

    order = [e.result.referral_id for e in load_entries(isolated_settings)]
    assert order == ["emergency", "disputed_p3", "agreed_p3", "routine"]

    page = render_worklist_html(load_entries(isolated_settings), isolated_settings.output_dir)
    assert page.index("emergency") < page.index("disputed_p3") < page.index("agreed_p3") < page.index("routine")
    assert "Second opinion P2: Renal tumour" in page
    assert "4 referrals: 1 at P1, 1 at P2, 1 at P3, 1 at P4" in page


def test_worklist_escapes_referral_content_and_allows_no_scripts(isolated_settings: Settings) -> None:
    _store(isolated_settings, "x", "P4", None, complaint='<script>alert(1)</script> "quoted"')
    page = render_worklist_html(load_entries(isolated_settings), isolated_settings.output_dir)
    assert "<script" not in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in page
    assert "default-src 'none'" in page
    assert "http://" not in page and "https://" not in page


def test_worklist_file_is_owner_only_and_links_to_files(isolated_settings: Settings) -> None:
    _store(isolated_settings, "abc123_letter", "P4", "P4")
    (isolated_settings.output_dir / "P4" / "abc123_letter_letter.pdf").write_bytes(b"%PDF-1.4")
    path = write_worklist(isolated_settings)

    assert path == isolated_settings.output_dir / "worklist.html"
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    page = path.read_text(encoding="utf-8")
    assert 'href="P4/abc123_letter.summary.md"' in page
    assert 'href="P4/abc123_letter_letter.pdf"' in page


def test_worklist_skips_unreadable_results_and_handles_empty(isolated_settings: Settings) -> None:
    assert "No referrals have been processed yet" in write_worklist(isolated_settings).read_text(encoding="utf-8")
    (isolated_settings.output_dir / "P2" / "broken.triage.json").write_text("{not json", encoding="utf-8")
    _store(isolated_settings, "good", "P2", "P2")
    assert [e.result.referral_id for e in load_entries(isolated_settings)] == ["good"]
