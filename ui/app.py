"""
TalentMatch Pro - Streamlit Dashboard
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import plotly.graph_objects as go
import pandas as pd

from core.parser import extract_text, extract_name, extract_email, extract_phone, extract_experience_years
from core.matcher import load_model, compute_similarity, get_section_scores
from core.ranker import rank_candidates, to_dataframe
from utils.skills import skill_gap_analysis

st.set_page_config(
    page_title="TalentMatch Pro",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap');
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0e1a;
    color: #e8edf5;
}
.stApp { background-color: #0a0e1a; }
h1, h2, h3 {
    font-family: 'Syne', sans-serif !important;
    color: #ffffff !important;
}
.hero {
    background: linear-gradient(135deg, #0d1b2e 0%, #0a0e1a 100%);
    border: 1px solid #1e2d45; border-radius: 20px;
    padding: 40px 48px; margin-bottom: 32px;
}
.hero-tag {
    font-size: 11px; letter-spacing: 4px; text-transform: uppercase;
    color: #00d4ff; margin-bottom: 12px;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 48px;
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 8px;
    color: #ffffff;
}
.hero-title span { color: #00d4ff; }
.hero-sub { color: #6b7fa3; font-size: 16px; }
.metric-card {
    background: #111827; border: 1px solid #1e2d45;
    border-radius: 16px; padding: 20px 24px; text-align: center;
    margin-bottom: 8px;
}
.metric-label {
    font-size: 11px; letter-spacing: 2px;
    text-transform: uppercase; color: #6b7fa3; margin-bottom: 6px;
}
.metric-value {
    font-family: 'Syne', sans-serif;
    font-size: 36px; font-weight: 800;
}
.skill-tag {
    display: inline-block; margin: 3px;
    padding: 4px 12px; border-radius: 20px; font-size: 12px;
}
.matched {
    background: rgba(0,255,157,0.1); color: #00ff9d;
    border: 1px solid rgba(0,255,157,0.25);
}
.missing {
    background: rgba(255,77,109,0.1); color: #ff4d6d;
    border: 1px solid rgba(255,77,109,0.25);
}
.stButton > button {
    background: linear-gradient(135deg, #00d4ff, #0099cc) !important;
    color: #0a0e1a !important; font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important; font-size: 16px !important;
    border: none !important; border-radius: 12px !important;
    padding: 14px 40px !important; width: 100% !important;
}
div[data-testid="stTextArea"] textarea {
    background: #111827 !important; color: #e8edf5 !important;
    border: 1px solid #1e2d45 !important; border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_model():
    return load_model()

model = get_model()

st.markdown("""
<div class="hero">
  <div class="hero-tag">Smart Recruitment Technology - 2026</div>
  <div class="hero-title">Talent<span>Match</span> Pro</div>
  <div class="hero-sub">Semantic Resume Screening using Sentence Transformers and Cosine Similarity</div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### Job Description")
    jd_text = st.text_area(
        label="jd",
        placeholder="Paste the full job description here...",
        height=300,
        label_visibility="collapsed",
    )

with col2:
    st.markdown("### Upload Resumes")
    uploaded_files = st.file_uploader(
        label="resumes",
        type=["pdf", "docx"],
        accept_multiple_files=True,
        label_visibility="collapsed",
    )
    if uploaded_files:
        st.success(f"{len(uploaded_files)} resume(s) ready")

st.markdown("<br>", unsafe_allow_html=True)
analyze = st.button("ANALYZE CANDIDATES")

if analyze:
    if not jd_text.strip():
        st.error("Please enter a job description.")
        st.stop()
    if not uploaded_files:
        st.error("Please upload at least one resume.")
        st.stop()

    candidates = []

    with st.spinner("Running semantic analysis..."):
        bar = st.progress(0)
        for i, file in enumerate(uploaded_files):
            text = extract_text(file, file.name)
            name = extract_name(text)
            email = extract_email(text)
            phone = extract_phone(text)
            exp_yrs = extract_experience_years(text)
            sim_score = compute_similarity(text, jd_text, model)
            section_scores = get_section_scores(text, jd_text, model)
            gap = skill_gap_analysis(text, jd_text)

            candidates.append({
                "name": name,
                "email": email,
                "phone": phone,
                "file": file.name,
                "experience_years": exp_yrs,
                "similarity_score": sim_score,
                "section_scores": section_scores,
                "gap": gap,
            })
            bar.progress((i + 1) / len(uploaded_files))

    ranked = rank_candidates(candidates)

    st.markdown("---")
    st.markdown("### Summary")

    total = len(ranked)
    strong = sum(1 for c in ranked if c["label"] == "Strong Match")
    good = sum(1 for c in ranked if c["label"] == "Good Match")
    avg_score = round(sum(c["final_score"] for c in ranked) / total, 1)
    top_score = ranked[0]["final_score"]

    m1, m2, m3, m4, m5 = st.columns(5)
    for col, label, value, color in [
        (m1, "Total Screened", total, "#00d4ff"),
        (m2, "Strong Matches", strong, "#00ff9d"),
        (m3, "Good Matches", good, "#00d4ff"),
        (m4, "Average Score", f"{avg_score}%", "#ffb020"),
        (m5, "Top Score", f"{top_score}%", "#00ff9d"),
    ]:
        col.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value" style="color:{color}">{value}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### Score Comparison")

    fig = go.Figure(go.Bar(
        x=[c["name"] for c in ranked],
        y=[c["final_score"] for c in ranked],
        marker_color=[c["label_color"] for c in ranked],
        text=[f"{c['final_score']}%" for c in ranked],
        textposition="outside",
        marker_line_width=0,
    ))
    fig.update_layout(
        paper_bgcolor="#0a0e1a", plot_bgcolor="#111827",
        font=dict(color="#e8edf5", family="DM Sans"),
        xaxis=dict(gridcolor="#1e2d45"),
        yaxis=dict(gridcolor="#1e2d45", range=[0, 115]),
        margin=dict(t=20, b=20, l=20, r=20),
        height=340, bargap=0.35,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Rankings Table")
    df = to_dataframe(ranked)
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("### Detailed Profiles")

    for c in ranked:
        score = c["similarity_score"]
        label = c["label"]
        color = c["label_color"]
        gap = c["gap"]

        with st.expander(
            f"#{c['rank']}  {c['name']}  -  {c['final_score']}%  |  {label}",
            expanded=(c["rank"] == 1),
        ):
            left, right = st.columns([1, 1], gap="large")

            with left:
                st.markdown(f"**Email:** {c['email']}")
                st.markdown(f"**Phone:** {c['phone']}")
                st.markdown(f"**File:** {c['file']}")
                st.markdown(f"**Experience:** {c['experience_years']:.0f} years")
                st.markdown(
                    f"**Status:** <span style='color:{color};font-weight:700'>{label}</span>",
                    unsafe_allow_html=True,
                )
                st.markdown(f"**Skill Match Rate:** {gap['match_rate']}%")

            with right:
                section = c["section_scores"]
                fig_r = go.Figure(go.Scatterpolar(
                    r=list(section.values()),
                    theta=list(section.keys()),
                    fill="toself",
                    fillcolor="rgba(0,212,255,0.12)",
                    line=dict(color="#00d4ff", width=2),
                ))
                fig_r.update_layout(
                    polar=dict(
                        bgcolor="#111827",
                        radialaxis=dict(
                            visible=True, range=[0, 100],
                            gridcolor="#1e2d45", color="#6b7fa3",
                        ),
                        angularaxis=dict(gridcolor="#1e2d45", color="#e8edf5"),
                    ),
                    paper_bgcolor="#0a0e1a",
                    font=dict(color="#e8edf5"),
                    margin=dict(t=10, b=10, l=10, r=10),
                    height=240,
                    showlegend=False,
                )
                st.plotly_chart(fig_r, use_container_width=True)

            st.markdown("**Matched Skills**")
            if gap["matched_skills"]:
                st.markdown(
                    " ".join([
                        f'<span class="skill-tag matched">{s}</span>'
                        for s in gap["matched_skills"]
                    ]),
                    unsafe_allow_html=True,
                )
            else:
                st.caption("No matched skills detected.")

            st.markdown("**Missing Skills**")
            if gap["missing_skills"]:
                st.markdown(
                    " ".join([
                        f'<span class="skill-tag missing">{s}</span>'
                        for s in gap["missing_skills"]
                    ]),
                    unsafe_allow_html=True,
                )
            else:
                st.caption("No missing skills - excellent fit!")

            if gap["by_category"]:
                st.markdown("**Skills by Category**")
                for category, data in gap["by_category"].items():
                    with st.expander(f"{category}", expanded=False):
                        if data["matched"]:
                            st.markdown(
                                "Matched: " + " ".join([
                                    f'<span class="skill-tag matched">{s}</span>'
                                    for s in data["matched"]
                                ]),
                                unsafe_allow_html=True,
                            )
                        if data["missing"]:
                            st.markdown(
                                "Missing: " + " ".join([
                                    f'<span class="skill-tag missing">{s}</span>'
                                    for s in data["missing"]
                                ]),
                                unsafe_allow_html=True,
                            )

    st.markdown("---")
    st.markdown("### Export")
    csv = to_dataframe(ranked).to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Results as CSV",
        data=csv,
        file_name="talentmatch_results.csv",
        mime="text/csv",
    )
