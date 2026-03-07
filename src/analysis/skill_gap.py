import re

def extract_skills(text, skill_list):
    text = text.lower()
    found_skills = []

    for skill in skill_list:
        if re.search(r'\b' + re.escape(skill.lower()) + r'\b', text):
            found_skills.append(skill)

    return found_skills


def skill_gap_analysis(resume_text, job_text, skill_list):

    resume_skills = extract_skills(resume_text, skill_list)
    job_skills = extract_skills(job_text, skill_list)

    missing_skills = list(set(job_skills) - set(resume_skills))

    return resume_skills, job_skills, missing_skills