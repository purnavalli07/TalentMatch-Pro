import re

skills_db = [
    "python","java","sql","machine learning",
    "data analysis","pandas","numpy",
    "docker","kubernetes","git"
]


def extract_job_skills(job_text):

    job_text = job_text.lower()

    found_skills = []

    for skill in skills_db:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, job_text):
            found_skills.append(skill)

    return found_skills