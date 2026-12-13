"""Reviewer worklist: one offline HTML page listing every processed referral.

The page is rebuilt from the `*.triage.json` files under `io/output/` and ordered by review
priority (the more urgent of the assigned tier and the second-opinion tier), so a
reviewer opens the most worrying referrals first. It is a static file: no scripts, no
external resources, and a Content-Security-Policy that forbids both. Everything shown
comes from referral documents or model output, so every value is HTML-escaped.
"""

from __future__ import annotations

import html
import logging
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

from referral_triage.config import Settings
from referral_triage.safety import TIER_RANK, review_priority
from referral_triage.schemas import ReferralTriageResult
from referral_triage.store import write_secure_text

logger = logging.getLogger(__name__)

_TIERS = ("P1", "P2", "P3", "P4")
_RESULT_SUFFIX = ".triage.json"
_SUMMARY_SUFFIX = ".summary.md"

_STYLE = """
body { font: 15px/1.45 -apple-system, system-ui, sans-serif; margin: 2rem auto; max-width: 62rem; padding: 0 1rem; color: #1b1f24; }
h1 { font-size: 1.4rem; margin-bottom: .2rem; }
.notice { background: #fff4e5; border-left: 4px solid #c77700; padding: .6rem .9rem; margin: 1rem 0; }
.meta { color: #57606a; margin: 0 0 1rem; }
details { border: 1px solid #d0d7de; border-radius: 6px; margin: .5rem 0; background: #fff; }
details[open] { box-shadow: 0 1px 4px rgba(0,0,0,.08); }
summary { cursor: pointer; padding: .55rem .8rem; display: flex; flex-wrap: wrap; gap: .5rem; align-items: baseline; }
.body { padding: 0 .9rem .8rem; border-top: 1px solid #d0d7de; }
.badge { font-weight: 700; padding: .05rem .5rem; border-radius: 4px; color: #fff; }
.P1 { background: #b42318; } .P2 { background: #c2570a; } .P3 { background: #8a6d00; } .P4 { background: #4b5563; }
.flag { font-weight: 600; color: #b42318; }
.ok { color: #57606a; }
.small { color: #57606a; font-size: .88rem; }
.concern { font-weight: 600; }
h3 { font-size: .95rem; margin: .9rem 0 .25rem; }
ul { margin: .2rem 0 .2rem 1.1rem; padding: 0; }
blockquote { margin: .25rem 0; padding: .1rem .7rem; border-left: 3px solid #d0d7de; }
.unverified { border-left-color: #b42318; }
"""


@dataclass(frozen=True)
class WorklistEntry:
    result: ReferralTriageResult
    result_path: Path
    processed_at: datetime

    @property
    def priority(self) -> str:
        return review_priority(self.result)

    @property
    def sort_key(self) -> tuple[int, int, int, str]:
        r = self.result
        return (TIER_RANK[self.priority], 0 if r.requires_human_review else 1, TIER_RANK[r.priority_tier], r.referral_id)


def load_entries(settings: Settings) -> list[WorklistEntry]:
    """Read every stored result, most urgent review priority first. Unreadable files are skipped."""
    entries: list[WorklistEntry] = []
    for tier in _TIERS:
        for path in sorted((settings.output_dir / tier).glob(f"*{_RESULT_SUFFIX}")):
            try:
                result = ReferralTriageResult.model_validate_json(path.read_text(encoding="utf-8"))
            except Exception as exc:
                logger.warning("Skipping unreadable result file %s (%s)", path.name, type(exc).__name__)
                continue
            entries.append(WorklistEntry(result, path, datetime.fromtimestamp(path.stat().st_mtime)))
    return sorted(entries, key=lambda e: e.sort_key)


def _link(base: Path, target: Path, label: str) -> str:
    relative = target.relative_to(base).as_posix()
    return f'<a href="{html.escape(quote(relative), quote=True)}">{html.escape(label)}</a>'


def _source_documents(entry: WorklistEntry) -> list[Path]:
    """Archived source files for this referral (absent when it was processed with --keep-source)."""
    prefix = f"{entry.result.referral_id}_"
    return sorted(p for p in entry.result_path.parent.glob(f"{glob_escape(prefix)}*") if p.is_file())


def glob_escape(text: str) -> str:
    return "".join(f"[{ch}]" if ch in "*?[]" else ch for ch in text)


def _items(values: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{html.escape(v)}</li>" for v in values) + "</ul>"


def _render_entry(entry: WorklistEntry, base: Path) -> str:
    r = entry.result
    e = html.escape
    ex = r.extracted_data
    second = r.second_opinion
    age = str(ex.patient_age) if ex.patient_age is not None else "age not extracted"
    sex = ex.patient_sex or "sex not extracted"
    head = [
        f'<span class="badge {entry.priority}">{entry.priority}</span>',
        '<span class="flag">Review needed</span>' if r.requires_human_review else '<span class="ok">No review flag</span>',
        f"<span>{e(ex.chief_complaint)}</span>",
        f'<span class="small">{e(age)}, {e(sex)}</span>',
    ]
    if second is not None and entry.priority != r.priority_tier:
        head.append(f'<span class="concern">Second opinion {second.priority_tier}: {e(second.worst_plausible_cause)}</span>')
    head.append(f'<span class="small">assigned {r.priority_tier}</span>')

    body = [f'<p class="small">Referral ID: {e(r.referral_id)}. Processed {entry.processed_at:%Y-%m-%d %H:%M}.</p>']
    links = [_link(base, entry.result_path.with_name(entry.result_path.name.removesuffix(_RESULT_SUFFIX) + _SUMMARY_SUFFIX), "Full summary")]
    links += [_link(base, doc, "Referral document") for doc in _source_documents(entry)]
    body.append("<p>" + " &middot; ".join(links) + "</p>")
    if r.review_reasons:
        body.append("<h3>Why it is flagged</h3>" + _items(r.review_reasons))
    body.append(f"<h3>Model's justification (assigned {r.priority_tier})</h3><p>{e(r.clinical_justification)}</p>")
    if second is not None:
        body.append(
            f"<h3>Second opinion ({second.priority_tier}): {e(second.worst_plausible_cause)}</h3>" + _items(second.objective_findings)
        )
    if r.citations:
        quotes = []
        for c in r.citations:
            status = "verified" if c.verified is True else "UNVERIFIED" if c.verified is False else "not checked (image)"
            css = ' class="unverified"' if c.verified is False else ""
            quotes.append(f'<blockquote{css}>&ldquo;{e(c.exact_quote)}&rdquo; <span class="small">{e(c.source_section)}, {status}</span></blockquote>')
        body.append("<h3>Quotes from the letter</h3>" + "".join(quotes))
    return f"<details><summary>{''.join(head)}</summary><div class=\"body\">{''.join(body)}</div></details>"


def render_worklist_html(entries: list[WorklistEntry], base: Path, generated_at: datetime | None = None) -> str:
    """Build the full page. `base` is the directory the page is saved in, for relative links."""
    generated_at = generated_at or datetime.now()
    counts = {tier: sum(1 for entry in entries if entry.priority == tier) for tier in _TIERS}
    flagged = sum(1 for entry in entries if entry.result.requires_human_review)
    tally = ", ".join(f"{counts[tier]} at {tier}" for tier in _TIERS)
    cards = "".join(_render_entry(entry, base) for entry in entries) or "<p>No referrals have been processed yet.</p>"
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en"><head><meta charset="utf-8">'
        "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; style-src 'unsafe-inline'\">"
        f"<title>Referral worklist</title><style>{_STYLE}</style></head><body>"
        "<h1>Referral worklist</h1>"
        f'<p class="meta">{len(entries)} referrals: {tally}. {flagged} flagged for review. '
        f"Generated {generated_at:%Y-%m-%d %H:%M}.</p>"
        '<div class="notice">Decision support only. Every referral needs a clinician\'s own assessment. '
        "The order below uses the more urgent of the model's tier and its second opinion; "
        "a referral without a review flag is not confirmed safe. This page does not record your decision.</div>"
        f"{cards}</body></html>\n"
    )


def write_worklist(settings: Settings) -> Path:
    """Rebuild `io/output/worklist.html` (owner-readable only) and return its path."""
    path = settings.worklist_path
    write_secure_text(path, render_worklist_html(load_entries(settings), path.parent))
    return path
