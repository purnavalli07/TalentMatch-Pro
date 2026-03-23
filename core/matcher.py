"""
Matching Engine
Semantic embeddings using sentence-transformers + cosine similarity.
"""

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_model():
    return SentenceTransformer(MODEL_NAME)


def get_embedding(text: str, model) -> np.ndarray:
    return model.encode(text, convert_to_numpy=True)


def compute_similarity(resume_text: str, jd_text: str, model) -> float:
    """
    Focused semantic similarity — compares only the most relevant
    parts of the resume against the job description.
    """
    # Extract focused sections instead of full text
    skills_section     = _extract_section(resume_text, "skill")
    experience_section = _extract_section(resume_text, "experience")
    summary_section    = _extract_section(resume_text, "summary")

    # Build a focused resume representation
    focused_resume = " ".join(filter(None, [
        summary_section,
        skills_section,
        experience_section,
    ]))

    # Fall back to full text if sections not found
    if not focused_resume.strip():
        focused_resume = resume_text[:3000]

    resume_emb = get_embedding(focused_resume, model)
    jd_emb     = get_embedding(jd_text, model)

    score = cosine_similarity(
        resume_emb.reshape(1, -1),
        jd_emb.reshape(1, -1)
    )[0][0]

    return round(float(score) * 100, 2)


def get_section_scores(resume_text: str, jd_text: str, model) -> dict:
    sections = {
        "Overall Fit":  resume_text[:3000],
        "Skills":       _extract_section(resume_text, "skill"),
        "Experience":   _extract_section(resume_text, "experience"),
        "Education":    _extract_section(resume_text, "education"),
    }

    scores = {}
    for label, section_text in sections.items():
        text = section_text if section_text.strip() else resume_text[:500]
        scores[label] = compute_similarity(text, jd_text, model)

    return scores


def _extract_section(text: str, keyword: str) -> str:
    """
    Extract a named section from resume text.
    Handles both newline-separated and inline text.
    """
    import re

    # Normalize — add newlines before section headings
    normalized = re.sub(
        r'(SKILLS|EXPERIENCE|EDUCATION|SUMMARY|PROJECTS|OBJECTIVE)',
        r'\n\1',
        text,
        flags=re.IGNORECASE
    )

    lines = normalized.split("\n")
    section_lines = []
    inside = False

    for line in lines:
        if keyword.lower() in line.lower():
            inside = True
            continue
        if inside:
            # Stop at next section heading
            if any(h in line.upper() for h in
                   ["SKILLS", "EXPERIENCE", "EDUCATION",
                    "SUMMARY", "PROJECTS", "OBJECTIVE"]):
                break
            section_lines.append(line.strip())
            if len(section_lines) > 20:
                break

    return " ".join(filter(None, section_lines))