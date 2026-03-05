import pdfplumber
import docx
import re
import os


# -----------------------------
# TEXT EXTRACTION
# -----------------------------

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_text_from_docx(file_path):
    doc = docx.Document(file_path)
    return "\n".join([p.text for p in doc.paragraphs])


# -----------------------------
# CLEAN TEXT
# -----------------------------

def clean_text(text):

    text = text.replace(",", " ")
    text = text.replace("•", " ")
    text = text.replace("\n", " ")

    # fix merged words
    text = text.replace("DataStructuresandAlgorithms", "Data Structures Algorithms")

    text = re.sub(r"\s+", " ", text)

    return text


# -----------------------------
# FIELD EXTRACTION
# -----------------------------

def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.findall(pattern, text)

    return match[0] if match else None


def extract_phone(text):

    pattern = r"\+?\d[\d\s\-]{8,15}\d"

    match = re.findall(pattern, text)

    return match[0] if match else None


def extract_skills(text):

    skills_db = [
        "python","java","c","c++","javascript",
        "html","css","mysql","node.js","express.js",
        "git","github","data structures","algorithms",
        "vscode"
    ]

    text = text.lower()

    found = []

    for skill in skills_db:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found.append(skill)

    return found


# -----------------------------
# MAIN PARSER
# -----------------------------

def parse_resume(file_path):

    if file_path.endswith(".pdf"):
        text = extract_text_from_pdf(file_path)

    elif file_path.endswith(".docx"):
        text = extract_text_from_docx(file_path)

    else:
        return None

    text = clean_text(text)

    resume_data = {
        "file": os.path.basename(file_path),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text)
    }

    return resume_data


# -----------------------------
# PROCESS ALL RESUMES
# -----------------------------

def process_resumes(folder_path):

    results = []

    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        if file.endswith(".pdf") or file.endswith(".docx"):

            data = parse_resume(file_path)

            if data:
                results.append(data)

    return results


# -----------------------------
# RUN TEST
# -----------------------------

if __name__ == "__main__":

    folder = "data/resumes"

    print("\n======================================")
    print("        TalentMatch Resume Parser     ")
    print("======================================\n")

    print(f"Scanning folder: {folder}\n")

    results = process_resumes(folder)

    if not results:
        print("No resumes found.\n")

    for r in results:

        print("--------------------------------------")
        print(f"File   : {r['file']}")
        print("--------------------------------------")

        print(f"Email  : {r['email']}")
        print(f"Phone  : {r['phone']}")

        print("Skills :")
        if r["skills"]:
            for skill in r["skills"]:
                print(f"  - {skill}")
        else:
            print("  None detected")

        print("--------------------------------------\n")

    print("Parsing completed.\n")