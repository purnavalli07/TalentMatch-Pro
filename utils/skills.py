"""
Skills Taxonomy
100+ skills organized by category for extraction and gap analysis.
"""

SKILLS_TAXONOMY = {
    "Programming Languages": [
        "python", "java", "javascript", "typescript", "c++", "c#",
        "go", "rust", "kotlin", "swift", "r", "scala", "ruby",
        "php", "perl", "matlab", "bash", "shell scripting",
    ],
    "Web Development": [
        "html", "css", "react", "angular", "vue", "next.js",
        "node.js", "django", "flask", "fastapi", "spring boot",
        "rest api", "graphql", "tailwind", "bootstrap", "jquery",
    ],
    "Data & Machine Learning": [
        "machine learning", "deep learning", "nlp",
        "natural language processing", "computer vision",
        "tensorflow", "pytorch", "keras", "scikit-learn",
        "pandas", "numpy", "matplotlib", "seaborn",
        "hugging face", "transformers", "bert", "gpt",
        "llm", "rag", "fine tuning", "xgboost", "lightgbm",
        "random forest", "neural networks", "reinforcement learning",
    ],
    "Data Engineering": [
        "sql", "mysql", "postgresql", "mongodb", "redis",
        "elasticsearch", "apache spark", "hadoop", "kafka",
        "airflow", "dbt", "etl", "data pipeline", "snowflake",
        "bigquery", "databricks", "hive",
    ],
    "Cloud & DevOps": [
        "aws", "azure", "gcp", "google cloud", "docker",
        "kubernetes", "terraform", "ansible", "jenkins",
        "github actions", "ci/cd", "linux", "nginx",
        "microservices", "serverless", "lambda",
    ],
    "Tools & Practices": [
        "git", "github", "jira", "agile", "scrum",
        "excel", "tableau", "power bi", "figma",
        "unit testing", "pytest", "postman", "swagger",
        "object oriented programming", "design patterns",
        "system design", "api development",
    ],
    "Soft Skills": [
        "communication", "leadership", "teamwork",
        "problem solving", "critical thinking",
        "time management", "adaptability", "creativity",
        "collaboration", "project management", "mentoring",
    ],
}

# Flat list of all skills for easy lookup
ALL_SKILLS = [
    skill
    for skills in SKILLS_TAXONOMY.values()
    for skill in skills
]


def extract_skills(text: str) -> list:
    """Extract all matching skills from text."""
    text_lower = text.lower()
    return [skill for skill in ALL_SKILLS if skill in text_lower]


def skill_gap_analysis(resume_text: str, jd_text: str) -> dict:
    """
    Compare skills between resume and job description.

    Returns:
        matched_skills: Skills in both resume and JD
        missing_skills: Skills in JD but not in resume
        extra_skills:   Skills in resume but not in JD
        match_rate:     Percentage of JD skills found in resume
        by_category:    Breakdown of matched/missing per category
    """
    resume_skills = set(extract_skills(resume_text))
    jd_skills     = set(extract_skills(jd_text))

    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills
    extra   = resume_skills - jd_skills

    match_rate = (
        round(len(matched) / len(jd_skills) * 100, 1)
        if jd_skills else 0.0
    )

    # Per-category breakdown
    by_category = {}
    for category, skills in SKILLS_TAXONOMY.items():
        cat_jd      = set(skills) & jd_skills
        cat_matched = set(skills) & matched
        cat_missing = set(skills) & missing
        if cat_jd:
            by_category[category] = {
                "matched": sorted(cat_matched),
                "missing": sorted(cat_missing),
            }

    return {
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "extra_skills":   sorted(extra),
        "match_rate":     match_rate,
        "by_category":    by_category,
    }