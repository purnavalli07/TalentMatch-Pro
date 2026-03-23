# TalentMatch Pro

AI-Powered Resume Screening using Sentence Transformers

## Setup

pip install -r requirements.txt

## Run

streamlit run ui/app.py

## Structure

talentmatch_pro/
├── core/
│   ├── __init__.py
│   ├── parser.py
│   ├── matcher.py
│   └── ranker.py
├── utils/
│   ├── __init__.py
│   └── skills.py
├── ui/
│   ├── __init__.py
│   └── app.py
├── requirements.txt
└── README.md