"""
Ranking Module
Composite scoring combining semantic similarity + skill match rate.
"""

import pandas as pd
from typing import List


def rank_candidates(candidates: List[dict]) -> List[dict]:
    for c in candidates:
        c["final_score"] = _compute_final_score(c)

    sorted_candidates = sorted(
        candidates,
        key=lambda c: c.get("final_score", 0),
        reverse=True,
    )
    for i, c in enumerate(sorted_candidates, start=1):
        c["rank"]        = i
        c["label"]       = _get_label(c["final_score"])
        c["label_color"] = _get_color(c["label"])
    return sorted_candidates


def _compute_final_score(candidate: dict) -> float:
    """
    Weighted score:
    50% semantic similarity
    40% skill match
    10% experience
    """

    semantic_score = candidate.get("similarity_score", 0)
    skill_score = candidate.get("gap", {}).get("match_rate", 0)

    # experience normalization
    exp_years = candidate.get("experience_years", 0)
    exp_score = min(exp_years * 10, 100)  # 10 years → 100%

    final = (
        semantic_score * 0.5 +
        skill_score * 0.4 +
        exp_score * 0.1
    )

    return round(final, 2)


def to_dataframe(candidates: List[dict]) -> pd.DataFrame:
    rows = []
    for c in candidates:
        gap = c.get("gap", {})
        rows.append({
            "Rank":             c.get("rank"),
            "Name":             c.get("name", "Unknown"),
            "Email":            c.get("email", "N/A"),
            "Semantic Score":   c.get("similarity_score", 0),
            "Skill Match %":    gap.get("match_rate", 0),
            "Final Score":      c.get("final_score", 0),
            "Match Label":      c.get("label", ""),
            "Matched Skills":   len(gap.get("matched_skills", [])),
            "Missing Skills":   len(gap.get("missing_skills", [])),
            "Experience Yrs":   c.get("experience_years", 0),
        })
    return pd.DataFrame(rows)


def _get_label(score: float) -> str:
    if score >= 75:
        return "Strong Match"
    elif score >= 60:
        return "Good Match"
    elif score >= 40:
        return "Partial Match"
    else:
        return "Low Match"


def _get_color(label: str) -> str:
    return {
        "Strong Match":  "#00ff9d",
        "Good Match":    "#00d4ff",
        "Partial Match": "#ffb020",
        "Low Match":     "#ff4d6d",
    }.get(label, "#ffffff")