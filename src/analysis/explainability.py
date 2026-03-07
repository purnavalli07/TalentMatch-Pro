def explain_match(candidate_name, similarity_score, resume_skills, missing_skills):

    print(f"\nCandidate: {candidate_name}")
    print(f"Match Score: {similarity_score:.2f}%")

    print("\nMatched Skills:")
    if resume_skills:
        print(", ".join(resume_skills))
    else:
        print("None detected")

    print("\nMissing Skills:")
    if missing_skills:
        print(", ".join(missing_skills))
    else:
        print("None")