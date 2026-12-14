"""Shared pytest fixtures for synthetic referrals and isolated workspaces."""

from __future__ import annotations

import shutil
from pathlib import Path

import docx
import pymupdf
import pytest

from referral_triage.config import Settings

REPO_ROOT = Path(__file__).resolve().parent.parent
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures"


def create_pdf_fixture(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((50, 72), text, fontsize=11)
    doc.save(str(path))
    doc.close()
    return path


def create_docx_fixture(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    document = docx.Document()
    document.add_heading("Outpatient Neurology Referral", level=1)
    document.add_paragraph(
        "Patient is a 52-year-old male presenting with 6 weeks of moderate right-sided "
        "lumbar radiculopathy causing difficulty walking >200m. No bowel or bladder dysfunction, "
        "no saddle anesthesia, and intact motor strength."
    )
    table = document.add_table(rows=3, cols=2)
    table.cell(0, 0).text = "Vital"
    table.cell(0, 1).text = "Measurement"
    table.cell(1, 0).text = "Blood Pressure"
    table.cell(1, 1).text = "132/82 mmHg"
    table.cell(2, 0).text = "SpO2"
    table.cell(2, 1).text = "99% room air"
    document.save(str(path))
    return path


@pytest.fixture
def isolated_settings(tmp_path: Path) -> Settings:
    """Create a temporary workspace with the triage criteria and red-flag config copied in."""
    config_dir = tmp_path / "config"
    config_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(REPO_ROOT / "config" / "triage_criteria.yaml", config_dir / "triage_criteria.yaml")
    shutil.copy2(REPO_ROOT / "config" / "red_flags.yaml", config_dir / "red_flags.yaml")
    settings = Settings(
        base_dir=tmp_path,
        debounce_interval_seconds=0.05,
        debounce_stable_checks=2,
        enable_macos_notifications=False,
        criteria_path=None,  # ignore REFERRAL_CRITERIA and REFERRAL_RED_FLAGS from the developer's shell
        red_flags_file=None,
        enable_second_opinion=False,  # tests that need it pass a stub agent
        llm_connection_retry_wait_seconds=0.0,
    )
    settings.ensure_directories()
    return settings


@pytest.fixture
def p1_pdf_path(tmp_path: Path) -> Path:
    text = (
        "URGENT CARDIOLOGY / EMERGENCY REFERRAL\n"
        "Patient: 68-year-old male\n"
        "Chief Complaint: Crushing substernal chest pain radiating to left arm for 2 hours\n"
        "History: Acute onset substernal chest pressure with profuse diaphoresis and nausea.\n"
        "Vitals: BP 86/54 mmHg, HR 118 bpm, RR 24/min, SpO2 91% on room air, Temp 36.9 C.\n"
        "Medications: Atorvastatin 40mg, Lisinopril 10mg.\n"
        "Allergies: Penicillin.\n"
        "ECG: 2mm ST-segment elevation in leads V2-V4.\n"
    )
    return create_pdf_fixture(tmp_path / "synthetic_referral_p1.pdf", text)


@pytest.fixture
def p4_pdf_path(tmp_path: Path) -> Path:
    text = (
        "ROUTINE DERMATOLOGY REFERRAL\n"
        "Patient: 34-year-old female\n"
        "Chief Complaint: Stable mild atopic dermatitis on forearms for 3 years\n"
        "History: Long-standing mild dry patches responding partially to emollients. No infection, "
        "no systemic symptoms, requesting routine dermatology review for maintenance regimen.\n"
        "Vitals: BP 118/74 mmHg, HR 72 bpm, RR 14/min, SpO2 99% on room air, Temp 36.7 C.\n"
        "Medications: Cetirizine 10mg PRN.\n"
        "Allergies: None known.\n"
    )
    return create_pdf_fixture(tmp_path / "synthetic_referral_p4.pdf", text)


@pytest.fixture
def sample_docx_path(tmp_path: Path) -> Path:
    return create_docx_fixture(tmp_path / "sample_referral.docx")


@pytest.fixture
def sample_ccda_path() -> Path:
    return FIXTURES_DIR / "sample_ccda.xml"
