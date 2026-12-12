"""Build clinician review sheets from run_hard_evaluation.py --json-out results.

Each sheet lists every synthetic case in one set with the tier the case author expected,
what the model and the second opinion said on each run, and space for a clinician to
agree or correct. Disputed cases come first.

Usage:
    python tests/build_review_sheet.py RESULTS_DIR      # expects hard.json, held-out.json, held-out-2.json
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from hard_cases import TIER_RANK, HardCase
from run_hard_evaluation import load_cases

OUT_DIR = Path(__file__).resolve().parent.parent / "docs" / "clinical_review"
SETS = {
    "hard": "Hard set",
    "held-out": "Held-out set 1",
    "held-out-2": "Held-out set 2",
}


def _tiers(rows: list[dict], key: str) -> str:
    values = [("ERR" if r.get("error") or (key == "second_tier" and r.get("second_failed")) else r.get(key)) or "-" for r in rows]
    return values[0] if len(set(values)) == 1 else " / ".join(values)


def _reasons(case: HardCase, rows: list[dict]) -> list[str]:
    """Why a clinician should look at this case first; empty when nothing is in dispute."""
    reasons: list[str] = []
    verdicts = {r["verdict"] for r in rows}
    if "UNDER" in verdicts:
        reasons.append("model tier less urgent than expected")
    if "OVER" in verdicts:
        reasons.append("model tier more urgent than expected")
    if "ERROR" in verdicts:
        reasons.append("run error")
    flagged = [
        r for r in rows
        if r.get("second_tier") and r.get("final_tier") and TIER_RANK[r["second_tier"]] < TIER_RANK[r["final_tier"]]
    ]
    if flagged:
        reasons.append("second opinion more urgent than final tier")
    if any(r.get("red_flags") for r in rows):
        reasons.append("red-flag rule fired")
    if len({r.get("final_tier") for r in rows}) > 1 or len({r.get("second_tier") for r in rows}) > 1:
        reasons.append("result changed between runs")
    if len(case.acceptable) > 1:
        reasons.append("author accepted more than one tier")
    return reasons


def _case_block(case: HardCase, rows: list[dict], reasons: list[str]) -> list[str]:
    review = sum(1 for r in rows if r.get("requires_review"))
    lines = [
        f"### {case.case_id} ({case.category})",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| Expected tier (author) | {case.expected_tier} |",
        f"| Tiers the author accepts | {' or '.join(case.acceptable)} |",
        f"| Model tier, by run | {_tiers(rows, 'model_tier')} |",
        f"| Second-opinion tier, by run | {_tiers(rows, 'second_tier')} |",
        f"| Final tier, by run | {_tiers(rows, 'final_tier')} |",
        f"| Sent to human review | {review} of {len(rows)} runs |",
        f"| Why it is listed first | {'; '.join(reasons) or 'not in dispute'} |",
        f"| Author's reasoning | {case.note} |",
        "| **Clinician tier** | |",
        "| **Clinician comment** | |",
        "",
        "<details><summary>Referral text" + (" (shown to the model as a degraded scan)" if case.as_scan else "") + "</summary>",
        "",
        "~~~~text",
        case.text.strip(),
        "~~~~",
        "",
        "</details>",
        "",
    ]
    return lines


def build(results_dir: Path) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    index = [
        "# Clinical review sheets",
        "",
        "Every case here is synthetic. The expected tiers were assigned by the software agents that wrote the cases, "
        "not by a clinician, so the benchmark results depend on them being right.",
        "",
        "For each case, read the referral text, then fill in **Clinician tier** (P1 to P4, using "
        "`config/triage_criteria.yaml`) and a comment if you disagree with the expected tier. "
        "Disputed cases are listed first in each sheet.",
        "",
        "Regenerate with `python tests/build_review_sheet.py RESULTS_DIR` after a "
        "`run_hard_evaluation.py --json-out` run. Regenerating overwrites anything typed into these files.",
        "",
        "| Sheet | Cases | Listed first |",
        "| --- | --- | --- |",
    ]
    for key, title in SETS.items():
        path = results_dir / f"{key}.json"
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        by_case: dict[str, list[dict]] = defaultdict(list)
        for record in data["records"]:
            by_case[record["case_id"]].append(record)
        runs = max((r["run"] for r in data["records"]), default=0)
        cases = [c for c in load_cases(key) if c.case_id in by_case]
        with_reasons = [(c, _reasons(c, by_case[c.case_id])) for c in cases]
        disputed = [(c, r) for c, r in with_reasons if r and r != ["author accepted more than one tier"]]
        rest = [(c, r) for c, r in with_reasons if (c, r) not in disputed]
        lines = [
            f"# Clinical review: {title}",
            "",
            f"Model: `{data['model']}`. Runs: {runs}. Cases: {len(cases)}. All cases are synthetic.",
            "",
            "Where a row shows one tier, every run gave that tier. Where it shows several, they are in run order.",
            "",
            f"## Review first ({len(disputed)} cases)",
            "",
        ]
        for case, reasons in disputed:
            lines += _case_block(case, by_case[case.case_id], reasons)
        lines += [f"## Remaining cases ({len(rest)})", ""]
        for case, reasons in rest:
            lines += _case_block(case, by_case[case.case_id], reasons)
        out = OUT_DIR / f"{key}.md"
        out.write_text("\n".join(lines), encoding="utf-8")
        index.append(f"| [{title}]({key}.md) | {len(cases)} | {len(disputed)} |")
    (OUT_DIR / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
