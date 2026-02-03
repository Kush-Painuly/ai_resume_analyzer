# AI Resume Analyzer

A Django-based web application that analyzes resumes against job descriptions using **semantic similarity**, providing explainable and actionable feedback.

## Why This Project
Traditional resume screeners rely on keyword matching, which fails when candidates use different wording. This project uses **sentence-level semantic embeddings** to evaluate alignment more realistically.

## Features
- Resume upload (PDF / TXT)
- Semantic requirement matching using Sentence Transformers
- Match percentage based on AI similarity
- Human-readable matched and missing skills
- Asynchronous UX using HTMX
- Modern UI with Tailwind CSS
- Fully local AI (no paid APIs)

## Tech Stack
- Python 3.11+
- Django
- SentenceTransformers (MiniLM)
- Scikit-learn
- HTMX
- Tailwind CSS

## How It Works
1. Resume and job description text is extracted
2. Sentences are converted into embeddings
3. Cosine similarity is used to match requirements
4. Results are mapped to standardized skill labels
5. Users receive transparent match feedback

## Setup
```bash
pip install -r requirements.txt
python manage.py runserver
