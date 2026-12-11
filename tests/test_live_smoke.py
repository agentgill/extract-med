"""Opt-in live smoke tests against the local model runtime.

The rest of the suite stubs the model, so it cannot catch model-behaviour
regressions such as runaway structured output or criteria text quoted as a
citation. These tests run the real pipeline end to end and are skipped unless
REFERRAL_LIVE_TESTS=1 is set (requires Ollama serving the configured model):

    REFERRAL_LIVE_TESTS=1 pytest tests/test_live_smoke.py
"""

from __future__ import annotations

import os
import time
from pathlib import Path

import pytest

from referral_triage.config import Settings
from referral_triage.pipeline import ReferralPipeline, describe_error

pytestmark = pytest.mark.skipif(
    os.environ.get("REFERRAL_LIVE_TESTS") != "1",
    reason="live model tests are opt-in: set REFERRAL_LIVE_TESTS=1",
)

# Generous per-referral budget; a healthy run takes well under 10 seconds.
MAX_SECONDS_PER_REFERRAL = 60.0


async def _process(path: Path, settings: Settings):
    pipeline = ReferralPipeline(settings=settings)
    started = time.perf_counter()
    result = await pipeline.process_file(path, move_source=False)
    elapsed = time.perf_counter() - started
    assert result is not None, f"live processing failed: {describe_error(pipeline.last_error)}"
    assert elapsed < MAX_SECONDS_PER_REFERRAL, f"took {elapsed:.1f}s"
    return result


def _assert_grounded(result) -> None:
    assert result.citations, "expected at least one citation"
    assert all(c.verified is True for c in result.citations), "citation not found verbatim in source"
    assert result.matched_criteria_rules, "expected at least one matched rule_id"


async def test_live_emergency_pdf_is_p1_and_reviewed(p1_pdf_path: Path, isolated_settings: Settings) -> None:
    result = await _process(p1_pdf_path, isolated_settings)
    assert result.priority_tier == "P1"
    assert result.requires_human_review is True
    _assert_grounded(result)


async def test_live_routine_pdf_is_p4(p4_pdf_path: Path, isolated_settings: Settings) -> None:
    result = await _process(p4_pdf_path, isolated_settings)
    assert result.priority_tier == "P4"
    _assert_grounded(result)


async def test_live_docx_completes_with_grounded_citations(
    sample_docx_path: Path, isolated_settings: Settings
) -> None:
    result = await _process(sample_docx_path, isolated_settings)
    assert result.priority_tier in ("P2", "P3")
    _assert_grounded(result)


async def test_live_ccda_completes_with_grounded_citations(
    sample_ccda_path: Path, isolated_settings: Settings
) -> None:
    result = await _process(sample_ccda_path, isolated_settings)
    assert result.priority_tier in ("P1", "P2")
    _assert_grounded(result)
