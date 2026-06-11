# 🎯 TalentMatch Pro

### AI-Powered Resume Screening & Candidate Ranking System

TalentMatch Pro is an intelligent recruitment platform that automates resume screening and candidate ranking using Natural Language Processing (NLP) and semantic similarity techniques.

The system analyzes resumes against job descriptions, extracts relevant skills, calculates similarity scores, and ranks candidates based on their suitability for a given role.

🌐 **Live Demo:** https://talentmatch-pro.streamlit.app/

---

## 🚀 Features

### 📄 Resume Parsing

* Extracts content from uploaded resumes.
* Processes candidate information for further analysis.

### 🧠 Semantic Similarity Matching

* Uses Sentence Transformers to understand contextual meaning.
* Compares resumes against job descriptions beyond simple keyword matching.

### 🎯 Skill Extraction

* Identifies important technical skills from candidate resumes.
* Matches skills against job requirements.

### 📊 Candidate Ranking

* Generates similarity scores.
* Ranks candidates according to relevance and skill alignment.

### ⚡ Interactive Dashboard

* Built with Streamlit.
* Simple interface for recruiters and hiring teams.

---

## 🎯 Problem Statement

Recruiters often spend significant time manually reviewing resumes and matching candidates to job descriptions.

Traditional keyword-based screening can overlook qualified candidates due to variations in wording and resume structure.

TalentMatch Pro solves this challenge by leveraging NLP and semantic similarity techniques to evaluate candidates more intelligently and efficiently.

---

## 🏗️ Project Structure

```text
TalentMatch-Pro
│
├── core
│   ├── matcher.py      # Semantic similarity engine
│   ├── parser.py       # Resume parsing logic
│   └── ranker.py       # Candidate ranking system
│
├── ui
│   └── app.py          # Streamlit user interface
│
├── utils
│   └── skills.py       # Skill extraction utilities
│
├── requirements.txt
└── README.md
```

---

## 🔄 Application Workflow

```text
Resume Upload
      │
      ▼
Resume Parsing
      │
      ▼
Skill Extraction
      │
      ▼
Semantic Similarity Matching
      │
      ▼
Candidate Ranking
      │
      ▼
Results Dashboard
```

---

## 🛠️ Tech Stack

### Programming Language

* Python

### AI & NLP

* Sentence Transformers
* Natural Language Processing (NLP)

### Framework

* Streamlit

### Tools

* Git
* GitHub

---

## 💡 Key Learning Outcomes

Through this project, I gained hands-on experience in:

* Natural Language Processing
* Semantic Similarity Models
* Sentence Transformers
* Resume Parsing Techniques
* Candidate Ranking Systems
* Streamlit Application Development
* Modular Python Project Architecture

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/purnavalli07/TalentMatch-Pro.git
cd TalentMatch-Pro
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run ui/app.py
```

---

## 🚀 Future Improvements

* Batch processing of multiple resumes
* Advanced candidate analytics
* Skill gap analysis
* Interview recommendation system
* ATS integration
* Recruiter dashboard enhancements

---

## 👨‍💻 Author

### Ryali Purnavalli

Software Engineer | Full Stack Developer | MERN Stack Developer | AI Builder

📧 Email: [purnavalliryali@gmail.com](mailto:purnavalliryali@gmail.com)

💼 LinkedIn: https://linkedin.com/in/purnavalli-ryali

🌐 Portfolio: https://portfolio-chi-gilt-94.vercel.app

🐙 GitHub: https://github.com/purnavalli07

---

⭐ If you found this project interesting, consider giving it a star.
