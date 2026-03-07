import os
from parser.resume_parser import extract_text_from_pdf
from matching.semantic_matching import calculate_semantic_similarity
from analysis.skill_gap import skill_gap_analysis
from analysis.explainability import explain_match

RESUME_FOLDER = "data/resumes"
JOB_DESCRIPTION_FILE = "data/job_description.txt"

skill_list = [
    "python", "machine learning", "deep learning",
    "sql", "aws", "docker", "kubernetes",
    "data analysis", "nlp", "pandas", "tensorflow"
]


def load_job_description():
    with open(JOB_DESCRIPTION_FILE, "r", encoding="utf-8") as f:
        return f.read()


def main():

    job_text = load_job_description()

    results = []

    for file in os.listdir(RESUME_FOLDER):

        if file.endswith(".pdf"):

            resume_path = os.path.join(RESUME_FOLDER, file)
            resume_text = extract_text_from_pdf(resume_path)

            similarity = calculate_semantic_similarity(resume_text, job_text)

            results.append((file, similarity, resume_text))

    results.sort(key=lambda x: x[1], reverse=True)

    print("\nCandidate Ranking\n")

    for rank, (file, score, resume_text) in enumerate(results, 1):

        print(f"{rank}. {file} → {score:.2f}%")

        resume_skills, job_skills, missing_skills = skill_gap_analysis(
            resume_text, job_text, skill_list
        )

        explain_match(file, score, resume_skills, missing_skills)


if __name__ == "__main__":
    main()