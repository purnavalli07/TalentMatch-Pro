import os
import sys
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# allow Python to access the src folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from parser.resume_parser import extract_text_from_pdf


# --------------------------------------------------
# Load Sentence-BERT model
# --------------------------------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")


# --------------------------------------------------
# Semantic similarity function
# --------------------------------------------------

def calculate_semantic_similarity(resume_text, job_text):

    resume_embedding = model.encode([resume_text])
    job_embedding = model.encode([job_text])

    similarity = cosine_similarity(resume_embedding, job_embedding)

    score = round(similarity[0][0] * 100, 2)

    return round(score, 2)


# --------------------------------------------------
# Rank resumes
# --------------------------------------------------

def rank_resumes(resumes_folder, job_text):

    results = []

    for file in os.listdir(resumes_folder):

        if file.endswith(".pdf"):

            file_path = os.path.join(resumes_folder, file)

            resume_text = extract_text_from_pdf(file_path)

            score = calculate_semantic_similarity(resume_text, job_text)

            results.append((file, score))

    results.sort(key=lambda x: x[1], reverse=True)

    return results


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":

    resumes_folder = "data/resumes"
    job_file = "data/job_description.txt"

    if not os.path.exists(job_file):
        print("Job description file not found")
        exit()

    with open(job_file, "r", encoding="utf-8") as f:
        job_text = f.read()

    ranked_candidates = rank_resumes(resumes_folder, job_text)

    print("\nCandidate Ranking\n")

    for i, (name, score) in enumerate(ranked_candidates, start=1):
        print(f"{i}. {name} → {score:.2f}% match")