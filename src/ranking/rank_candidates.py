import os
import sys

sys.path.append("src")

from parser.resume_parser import extract_text_from_pdf
from matching.semantic_matching import calculate_semantic_similarity
from job_analyzer.job_parser import extract_job_skills


def rank_resumes(resume_folder, job_file):

    with open(job_file, "r", encoding="utf-8") as f:
        job_text = f.read()

    job_skills = extract_job_skills(job_text)

    results = []

    for file in os.listdir(resume_folder):

        if file.endswith(".pdf"):

            path = os.path.join(resume_folder, file)

            resume_text = extract_text_from_pdf(path)

            score = calculate_semantic_similarity(resume_text, job_text)

            results.append((file, score))

    results.sort(key=lambda x: x[1], reverse=True)

    return results


if __name__ == "__main__":

    resumes = "data/resumes"
    job_file = "data/job_description.txt"

    ranked = rank_resumes(resumes, job_file)

    print("\nCandidate Ranking\n")

    for i, (name, score) in enumerate(ranked, start=1):

        print(f"{i}. {name} → {score:.2f}% match")