"""
resume_parser.py
Extracts raw text and candidate bullet points from an uploaded resume PDF.
"""
import io
import re
from typing import List, Dict

import pdfplumber

BULLET_PREFIXES = ("•", "-", "*", "◦", "▪", "‣", "·")


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract all text from a PDF file's raw bytes."""
    text_chunks = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text_chunks.append(page_text)
    return "\n".join(text_chunks).strip()


def extract_bullets(raw_text: str) -> List[str]:
    """
    Pull out likely resume bullet points (achievement/experience lines).
    Falls back to sentence-like lines if no explicit bullet markers exist.
    """
    lines = [ln.strip() for ln in raw_text.splitlines() if ln.strip()]
    bullets = []

    for line in lines:
        if line.startswith(BULLET_PREFIXES):
            cleaned = line.lstrip("".join(BULLET_PREFIXES)).strip()
            if len(cleaned.split()) >= 4:
                bullets.append(cleaned)

    if not bullets:
        # Fallback: treat reasonably long lines that look like accomplishments
        # (start with a verb-like capitalized word, contain a digit or action verb)
        action_pattern = re.compile(
            r"^(Led|Built|Developed|Designed|Created|Managed|Implemented|"
            r"Improved|Increased|Reduced|Launched|Analyzed|Collaborated|"
            r"Engineered|Optimized|Automated|Coordinated|Delivered|Drove|"
            r"Spearheaded|Founded|Wrote|Researched)",
            re.IGNORECASE,
        )
        for line in lines:
            if len(line.split()) >= 5 and action_pattern.match(line):
                bullets.append(line)

    return bullets


def guess_skills_section(raw_text: str) -> str:
    """Naively locate a 'Skills' section for quick reference."""
    match = re.search(
        r"(skills|technical skills|technologies)[:\n](.*?)(\n\n|\Z)",
        raw_text,
        re.IGNORECASE | re.DOTALL,
    )
    return match.group(2).strip() if match else ""


def parse_resume(file_bytes: bytes) -> Dict:
    raw_text = extract_text_from_pdf(file_bytes)
    if not raw_text:
        raise ValueError(
            "Could not extract any text from this PDF. It may be a scanned "
            "image without a text layer."
        )
    return {
        "raw_text": raw_text,
        "bullets": extract_bullets(raw_text),
        "skills_section": guess_skills_section(raw_text),
    }
