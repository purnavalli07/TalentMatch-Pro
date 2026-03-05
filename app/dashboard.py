import streamlit as st

st.title("TalentMatch Pro")

st.write("AI Resume Screening System")

uploaded_file = st.file_uploader("Upload Resume")

job_description = st.text_area("Enter Job Description")

if uploaded_file and job_description:
    st.write("Processing...")