"""
Resume Parser
Extracts and cleans text from PDF and DOCX files.
"""

import re
import pdfplumber
from docx import Document


def extract_text(file, filename: str) -> str:
    """
    Extract text from uploaded resume file.

    Args:
        file:     File object from Streamlit uploader
        filename: Original filename string

    Returns:
        Cleaned plain text string
    """
    ext = filename.lower().split(".")[-1]
    if ext == "pdf":
        return _extract_pdf(file)
    elif ext in ("docx", "doc"):
        return _extract_docx(file)
    return ""


def _extract_pdf(file) -> str:
    text = ""
    try:
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        text = f"[PDF Error: {e}]"
    return _clean(text)


def _extract_docx(file) -> str:
    text = ""
    try:
        doc = Document(file)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        text = f"[DOCX Error: {e}]"
    return _clean(text)


def _clean(text: str) -> str:
    import re
    # Preserve newlines around section headings
    text = re.sub(
        r'(SKILLS|EXPERIENCE|EDUCATION|SUMMARY|PROJECTS|OBJECTIVE)',
        r'\n\1\n',
        text,
        flags=re.IGNORECASE
    )
    # Remove excessive whitespace but keep newlines
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)
    return text.strip()



def extract_name(text: str) -> str:
    """Extract candidate name from first lines of resume."""
    lines = [l.strip() for l in text.split() if l.strip()]
    # Try to get first 2-3 words that look like a name
    name_parts = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        words = line.split()
        # A name line has 2-4 words, all starting with capital letters
        # and does not contain @ or : or digits
        if (2 <= len(words) <= 4
                and all(w[0].isupper() for w in words if w)
                and "@" not in line
                and ":" not in line
                and not any(c.isdigit() for c in line)):
            return line
    return text.split("\n")[0][:30] if text else "Unknown"

def extract_email(text: str) -> str:
    match = re.search(
        r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}", text
    )
    return match.group() if match else "N/A"


def extract_phone(text: str) -> str:
    match = re.search(r"(\+?\d[\d\s\-()]{8,14}\d)", text)
    return match.group().strip() if match else "N/A"


def extract_experience_years(text: str) -> float:
    """Estimate years of experience from resume text."""
    patterns = [
        r"(\d+)\+?\s*years?\s+of\s+experience",
        r"experience[:\s]+(\d+)\+?\s*years?",
        r"(\d+)\s*yrs?\s+exp",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1))
    return 0.0