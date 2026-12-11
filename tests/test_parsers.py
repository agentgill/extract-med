"""Unit tests for multi-format document parsing and security hardening."""

from __future__ import annotations

from pathlib import Path

import pymupdf
import pytest

from referral_triage.config import Settings
from referral_triage.parsers import parse_document
from referral_triage.schemas import DocumentParsingError


async def test_parse_pdf_native_text(p1_pdf_path: Path, isolated_settings: Settings) -> None:
    payload = await parse_document(p1_pdf_path, isolated_settings)
    assert payload.detected_format == "pdf"
    assert "substernal chest pain" in payload.text_content.lower()
    assert payload.image_buffers == []
    assert payload.truncated is False


async def test_parse_pdf_vision_fallback_for_low_text(tmp_path: Path, isolated_settings: Settings) -> None:
    blank_pdf = tmp_path / "scanned_like.pdf"
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((50, 72), "Scan p1", fontsize=10)
    doc.save(str(blank_pdf))
    doc.close()

    payload = await parse_document(blank_pdf, isolated_settings)
    assert payload.detected_format == "pdf"
    assert len(payload.image_buffers) == 1
    assert payload.image_buffers[0].startswith(b"\x89PNG")


async def test_parse_docx_extracts_paragraphs_and_markdown_tables(
    sample_docx_path: Path, isolated_settings: Settings
) -> None:
    payload = await parse_document(sample_docx_path, isolated_settings)
    assert payload.detected_format == "docx"
    assert "lumbar radiculopathy" in payload.text_content.lower()
    assert "| Blood Pressure | 132/82 mmHg |" in payload.text_content


async def test_parse_ccda_xml(sample_ccda_path: Path, isolated_settings: Settings) -> None:
    payload = await parse_document(sample_ccda_path, isolated_settings)
    assert payload.detected_format == "ccda_xml"
    assert "Dysphagia" in payload.text_content
    assert "Omeprazole" in payload.text_content
    assert "Oxygen saturation = 98 %" in payload.text_content


async def test_parse_ccda_rejects_malformed_xml(tmp_path: Path, isolated_settings: Settings) -> None:
    bad_xml = tmp_path / "corrupt.xml"
    bad_xml.write_text("<ClinicalDocument><unclosed>", encoding="utf-8")

    with pytest.raises(DocumentParsingError) as exc_info:
        await parse_document(bad_xml, isolated_settings)
    assert exc_info.value.file_path == bad_xml


async def test_parse_unsupported_extension_raises(tmp_path: Path, isolated_settings: Settings) -> None:
    bad_file = tmp_path / "notes.bin"
    bad_file.write_bytes(b"\x00\x01\x02\x03randombinary")

    with pytest.raises(DocumentParsingError):
        await parse_document(bad_file, isolated_settings)
