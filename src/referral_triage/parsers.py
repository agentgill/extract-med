"""Multi-format medical referral document ingestion engine."""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Literal

import docx
import filetype
import pymupdf
from lxml import etree
from PIL import Image, UnidentifiedImageError

from referral_triage.config import Settings
from referral_triage.schemas import DocumentParsingError, ReferralPayload

SUPPORTED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}
HL7_NS = {"hl7": "urn:hl7-org:v3"}


def _detect_format(file_path: Path) -> tuple[Literal["pdf", "docx", "ccda_xml", "image"], str | None]:
    """Detect document format using magic-byte sniffing with extension fallback."""
    if not file_path.exists() or not file_path.is_file():
        raise DocumentParsingError("File does not exist or is not a regular file", file_path)

    kind = filetype.guess(str(file_path))
    mime = kind.mime if kind else None
    suffix = file_path.suffix.lower()

    if mime == "application/pdf" or suffix == ".pdf":
        return "pdf", mime or "application/pdf"
    if mime in {"image/png", "image/jpeg"} or suffix in SUPPORTED_IMAGE_EXTENSIONS:
        return "image", mime or f"image/{suffix.lstrip('.')}"
    if (
        mime == "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        or suffix == ".docx"
    ):
        return "docx", mime or "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    if suffix == ".xml" or mime in {"application/xml", "text/xml"}:
        return "ccda_xml", mime or "application/xml"

    # Sniff XML header for extensionless or text/plain files
    try:
        head = file_path.read_bytes()[:256].lstrip()
        if head.startswith(b"<?xml") or head.startswith(b"<ClinicalDocument"):
            return "ccda_xml", "application/xml"
    except OSError as exc:
        raise DocumentParsingError(f"Unable to read file header: {exc}", file_path, mime) from exc

    raise DocumentParsingError(
        f"Unsupported referral format (extension={suffix!r}, mime={mime!r})",
        file_path,
        mime,
    )


def _truncate_text(text: str, max_chars: int) -> tuple[str, bool]:
    if len(text) <= max_chars:
        return text, False
    return text[:max_chars] + "\n\n[TRUNCATED: Document exceeded context budget]", True


def _parse_pdf(file_path: Path, settings: Settings) -> ReferralPayload:
    try:
        doc = pymupdf.open(str(file_path))
    except Exception as exc:
        raise DocumentParsingError(f"Failed to open PDF: {exc}", file_path, "application/pdf") from exc

    try:
        page_count = len(doc)
        if page_count == 0:
            raise DocumentParsingError("PDF contains zero pages", file_path, "application/pdf")

        page_texts: list[str] = []
        total_words = 0
        for idx in range(1, page_count + 1):
            page = doc[idx - 1]
            text = page.get_text("text").strip()
            total_words += len(text.split())
            if text:
                page_texts.append(f"--- Page {idx} ---\n{text}")

        avg_words_per_page = total_words / page_count
        truncated = False
        image_buffers: list[bytes] = []

        if avg_words_per_page < settings.pdf_min_words_per_page:
            # Vision fallback for scanned / image-heavy PDFs
            pages_to_render = min(page_count, settings.max_vision_pages)
            if page_count > settings.max_vision_pages:
                truncated = True
            for idx in range(pages_to_render):
                pix = doc[idx].get_pixmap(dpi=settings.pdf_vision_dpi)
                image_buffers.append(pix.tobytes("png"))

        combined_text = "\n\n".join(page_texts)
        combined_text, text_truncated = _truncate_text(combined_text, settings.max_text_chars)
        truncated = truncated or text_truncated

        return ReferralPayload(
            source_path=file_path,
            source_filename=file_path.name,
            detected_format="pdf",
            text_content=combined_text,
            image_buffers=image_buffers,
            page_count=page_count,
            truncated=truncated,
            metadata={
                "avg_words_per_page": f"{avg_words_per_page:.1f}",
                "vision_fallback": str(bool(image_buffers)).lower(),
            },
        )
    except DocumentParsingError:
        raise
    except Exception as exc:
        raise DocumentParsingError(f"Failed to extract PDF content: {exc}", file_path, "application/pdf") from exc
    finally:
        doc.close()


def _table_to_markdown(table: docx.table.Table) -> str:
    rows: list[list[str]] = []
    for row in table.rows:
        cells = [" ".join(cell.text.split()) for cell in row.cells]
        rows.append(cells)
    if not rows:
        return ""

    col_count = max(len(r) for r in rows)
    normalized = [r + [""] * (col_count - len(r)) for r in rows]
    lines = [
        "| " + " | ".join(normalized[0]) + " |",
        "| " + " | ".join(["---"] * col_count) + " |",
    ]
    for r in normalized[1:]:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines)


def _parse_docx(file_path: Path, settings: Settings) -> ReferralPayload:
    mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    try:
        document = docx.Document(str(file_path))
    except Exception as exc:
        raise DocumentParsingError(f"Failed to open DOCX: {exc}", file_path, mime) from exc

    blocks: list[str] = []
    for para in document.paragraphs:
        text = para.text.strip()
        if text:
            blocks.append(text)
    for table in document.tables:
        md = _table_to_markdown(table)
        if md:
            blocks.append(md)

    combined = "\n\n".join(blocks)
    if not combined.strip():
        raise DocumentParsingError("DOCX contains no readable text or tables", file_path, mime)

    combined, truncated = _truncate_text(combined, settings.max_text_chars)
    return ReferralPayload(
        source_path=file_path,
        source_filename=file_path.name,
        detected_format="docx",
        text_content=combined,
        page_count=1,
        truncated=truncated,
        metadata={"tables_extracted": str(len(document.tables))},
    )


def _clean_xml_text(element: etree._Element) -> str:
    return " ".join("".join(element.itertext()).split())


def _parse_ccda_xml(file_path: Path, settings: Settings) -> ReferralPayload:
    mime = "application/xml"
    # Hardened XMLParser: disable external entity resolution & network access (XXE defense)
    parser = etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        huge_tree=False,
        recover=False,
    )
    try:
        tree = etree.parse(str(file_path), parser)
        root = tree.getroot()
    except Exception as exc:
        raise DocumentParsingError(f"Malformed or unsafe C-CDA XML: {exc}", file_path, mime) from exc

    lines: list[str] = []

    # Document title
    titles = root.xpath("/hl7:ClinicalDocument/hl7:title/text()", namespaces=HL7_NS)
    if titles:
        lines.append(f"# {titles[0].strip()}")

    # Patient demographics
    gender_codes = root.xpath(
        "//hl7:recordTarget//hl7:patient/hl7:administrativeGenderCode/@code",
        namespaces=HL7_NS,
    )
    birth_times = root.xpath(
        "//hl7:recordTarget//hl7:patient/hl7:birthTime/@value",
        namespaces=HL7_NS,
    )
    if gender_codes or birth_times:
        lines.append("## Patient Demographics")
        if gender_codes:
            lines.append(f"- Gender Code: {gender_codes[0]}")
        if birth_times:
            lines.append(f"- Birth Time: {birth_times[0]}")

    # Structured sections
    sections = root.xpath("//hl7:section", namespaces=HL7_NS)
    for section in sections:
        sec_title_nodes = section.xpath("./hl7:title", namespaces=HL7_NS)
        sec_title = _clean_xml_text(sec_title_nodes[0]) if sec_title_nodes else "Section"
        sec_text_nodes = section.xpath("./hl7:text", namespaces=HL7_NS)
        sec_text = _clean_xml_text(sec_text_nodes[0]) if sec_text_nodes else ""

        lines.append(f"## C-CDA/{sec_title}")
        if sec_text:
            lines.append(sec_text)

        # Observations (vitals, problems, labs)
        for obs in section.xpath(".//hl7:observation", namespaces=HL7_NS):
            code_display = obs.xpath("./hl7:code/@displayName", namespaces=HL7_NS)
            val_val = obs.xpath("./hl7:value/@value", namespaces=HL7_NS)
            val_unit = obs.xpath("./hl7:value/@unit", namespaces=HL7_NS)
            val_display = obs.xpath("./hl7:value/@displayName", namespaces=HL7_NS)
            if code_display and (val_val or val_display):
                val_str = (
                    f"{val_val[0]} {val_unit[0]}".strip()
                    if val_val
                    else val_display[0]
                )
                lines.append(f"- Observation: {code_display[0]} = {val_str}")

        # Medications
        for med in section.xpath(".//hl7:substanceAdministration", namespaces=HL7_NS):
            med_names = med.xpath(
                ".//hl7:manufacturedMaterial/hl7:code/@displayName",
                namespaces=HL7_NS,
            )
            if med_names:
                lines.append(f"- Medication: {med_names[0]}")

    if not lines:
        # Fallback for non-namespaced or minimal XML
        raw_text = _clean_xml_text(root)
        if not raw_text:
            raise DocumentParsingError("C-CDA XML contains no extractable content", file_path, mime)
        lines.append(raw_text)

    combined = "\n".join(lines)
    combined, truncated = _truncate_text(combined, settings.max_text_chars)
    return ReferralPayload(
        source_path=file_path,
        source_filename=file_path.name,
        detected_format="ccda_xml",
        text_content=combined,
        page_count=1,
        truncated=truncated,
        metadata={"sections_extracted": str(len(sections))},
    )


def _parse_image(file_path: Path) -> ReferralPayload:
    try:
        with Image.open(file_path) as img:
            img.verify()
        raw_bytes = file_path.read_bytes()
    except (UnidentifiedImageError, OSError, Exception) as exc:
        raise DocumentParsingError(f"Corrupt or unreadable image: {exc}", file_path, "image/*") from exc

    return ReferralPayload(
        source_path=file_path,
        source_filename=file_path.name,
        detected_format="image",
        text_content="",
        image_buffers=[raw_bytes],
        page_count=1,
        truncated=False,
        metadata={"size_bytes": str(len(raw_bytes))},
    )


def _parse_document_sync(file_path: Path, settings: Settings) -> ReferralPayload:
    fmt, _mime = _detect_format(file_path)
    if fmt == "pdf":
        return _parse_pdf(file_path, settings)
    if fmt == "docx":
        return _parse_docx(file_path, settings)
    if fmt == "ccda_xml":
        return _parse_ccda_xml(file_path, settings)
    return _parse_image(file_path)


async def parse_document(
    file_path: Path,
    settings: Settings | None = None,
) -> ReferralPayload:
    """Parse a medical referral document asynchronously into a ReferralPayload."""
    active_settings = settings or Settings()
    return await asyncio.to_thread(_parse_document_sync, file_path, active_settings)
