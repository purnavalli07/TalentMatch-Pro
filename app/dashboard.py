import streamlit as st
import sys

sys.path.append("src")

from ranking.rank_candidates import rank_resumes

st.title("TalentMatch Pro - Resume Screening System")

resume_folder = "data/resumes"
job_file = "data/job_description.txt"

if st.button("Run Candidate Ranking"):

    ranked = rank_resumes(resume_folder, job_file)

    st.subheader("Candidate Ranking")

    for name, score in ranked:

        st.write(f"{name} → {score:.2f}% match")