# HR Resume & LinkedIn Shortlisting Agent

An AI-powered Applicant Tracking and Candidate Evaluation System that automates resume screening, semantic candidate matching, recruiter-assisted evaluation, and candidate ranking using NLP, embeddings, and Human-in-the-Loop (HITL) workflows.

---

# Overview

The HR Resume & LinkedIn Shortlisting Agent is designed to help recruiters efficiently evaluate large volumes of resumes against a Job Description (JD). The system parses resumes and JDs into structured JSON, performs semantic similarity matching using embeddings, computes weighted candidate scores, and generates ranked shortlists with explainable AI-backed recommendations.

The project combines:
- Resume Parsing
- Job Description Parsing# HR Resume & LinkedIn Shortlisting Agent

An AI-powered Applicant Tracking and Candidate Evaluation System that automates resume screening, semantic candidate matching, recruiter-assisted evaluation, and candidate ranking using NLP, embeddings, and Human-in-the-Loop (HITL) workflows.

---

# Overview

The HR Resume & LinkedIn Shortlisting Agent is designed to help recruiters efficiently evaluate large volumes of resumes against a Job Description (JD). The system parses resumes and JDs into structured JSON, performs semantic similarity matching using embeddings, computes weighted candidate scores, and generates ranked shortlists with explainable AI-backed recommendations.

The project combines:
- Resume Parsing
- Job Description Parsing
- Embedding-based Semantic Matching
- Weighted Rubric Scoring
- Human-in-the-Loop Recruiter Review
- Audit Logging
- Streamlit Dashboard
- PDF Report Generation

---

# Features

## Resume & JD Processing
- Upload resumes in PDF/DOCX format
- Upload JD as text, PDF, or DOCX
- Automatic parsing into structured JSON
- Candidate profile generation

## AI-Powered Candidate Matching
- Semantic similarity using Sentence Transformers
- Dimension-wise scoring:
  - Skills
  - Experience
  - Education
  - Projects
  - Communication
- Weighted ranking engine
- LLM-assisted hiring analysis

## Human-in-the-Loop (HITL)
- Recruiter score overrides
- Final recruiter decision
- Override reasoning
- Audit logging
- Automatic reranking after score updates

## Dashboard & Reports
- Futuristic Streamlit UI
- Ranked candidate table
- Candidate profile page
- Resume PDF preview
- Downloadable PDF reports

## Security & Guardrails
- Prompt injection sanitization
- File validation
- Safe file storage
- Audit trail logging
- Human supervision enforcement
- Structured JSON processing
- Hallucination mitigation

---

# System Architecture

```text
Job Description Upload
        ↓
JD Parsing
        ↓
Resume Upload
        ↓
Resume Parsing
        ↓
Candidate JSON Profiles
        ↓
Embedding Generation
        ↓
Semantic Similarity Matching
        ↓
Weighted Candidate Scoring
        ↓
AI Recommendation
        ↓
Human Recruiter Review
        ↓
Audit Logging
        ↓
Final Candidate Ranking
        ↓
PDF Report Generation
```

---

# Tech Stack

## Frontend
- Streamlit

## Backend
- Python

## NLP & AI
- SentenceTransformers
- Gemini API
- Cosine Similarity

## Resume Parsing
- PyMuPDF
- python-docx
- Regex-based section extraction

## Data Storage
- JSON-based architecture

## Reports
- ReportLab

## Security & Validation
- Pydantic
- Custom guardrails

---

# Project Structure

```text
HR_Assistant/
│
├── core/
│   ├── embeddings/
│   ├── jd_parser/
│   ├── resume_parser/
│   ├── scoring/
│   ├── pipeline/
│   └── llm/
│
├── frontend/
│   ├── pages/
│   ├── styles/
│   └── utils/
│
├── utils/
│   ├── prompt_guardrails.py
│   ├── audit_guardrails.py
│   ├── file_guardrails.py
│   ├── toxicity_guardrails.py
│   └── pii_guardrails.py
│
├── data/
│   ├── uploaded_resumes/
│   ├── parsed_resumes/
│   ├── scores/
│   ├── reports/
│   └── audit_logs.json
│
├── streamlit_app.py
├── requirements.txt
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone <repository_url>

cd HR_Assistant
```

---

# Create Virtual Environment

## Windows

```bash
python -m venv venv

venv\Scripts\activate
```

## Linux/Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
```

---

# Run Application

```bash
streamlit run frontend/streamlit_app.py
```

---

# Workflow

## Step 1
Upload Job Description

## Step 2
Upload Multiple Candidate Resumes

## Step 3
System automatically:
- Parses documents
- Generates embeddings
- Computes semantic similarity
- Calculates weighted scores
- Ranks candidates

## Step 4
Recruiter reviews:
- Candidate profile
- Resume preview
- AI-generated recommendation
- Dimension-wise scoring

## Step 5
Recruiter may:
- Override scores
- Add justification
- Approve/reject candidate

## Step 6
Generate downloadable PDF shortlist report

---

# Scoring Rubric

| Dimension | Weight |
|---|---|
| Skills Match | 30% |
| Experience Relevance | 25% |
| Education | 15% |
| Projects | 20% |
| Communication | 10% |

---

# Human-in-the-Loop Workflow

The system follows a Human-in-the-Loop (HITL) architecture where AI-generated recommendations are advisory rather than autonomous.

Recruiters can:
- Modify AI-generated scores
- Add override reasoning
- Approve/reject candidates
- Trigger automatic reranking

All manual interventions are logged in the audit trail system.

---

# Security & Guardrails

## Input Validation
- File type validation
- File size restrictions

## Prompt Injection Protection
- Sanitization of malicious prompts
- Blocked unsafe instructions

## Structured Output Validation
- JSON schema enforcement
- Controlled parsing pipeline

## Audit Logging
- Recruiter override tracking
- Timestamped decision history

## Safe AI Practices
- Human review enforcement
- Fallback scoring logic
- Reduced hallucination risk

---

# Future Improvements

- LinkedIn profile ingestion
- FAISS vector database integration
- Advanced LLM reasoning
- Multi-recruiter collaboration
- Interview recommendation engine
- Analytics dashboard
- Cloud deployment

---

# Sample Use Cases

- HR Resume Screening
- Applicant Tracking Systems (ATS)
- Internship Shortlisting
- Campus Recruitment
- AI Recruitment Automation
- Resume Recommendation Systems

---

# Screenshots

Add your Streamlit dashboard screenshots here.

Example:

```text
assets/dashboard.png
assets/candidate_profile.png
```

---

# Author

Ayush Singhal

AI Enablement Internship Project

---

# License

This project is intended for educational and internship demonstration purposes.
- Embedding-based Semantic Matching
- Weighted Rubric Scoring
- Human-in-the-Loop Recruiter Review
- Audit Logging
- Streamlit Dashboard
- PDF Report Generation

---

# Features

## Resume & JD Processing
- Upload resumes in PDF/DOCX format
- Upload JD as text, PDF, or DOCX
- Automatic parsing into structured JSON
- Candidate profile generation

## AI-Powered Candidate Matching
- Semantic similarity using Sentence Transformers
- Dimension-wise scoring:
  - Skills
  - Experience
  - Education
  - Projects
  - Communication
- Weighted ranking engine
- LLM-assisted hiring analysis

## Human-in-the-Loop (HITL)
- Recruiter score overrides
- Final recruiter decision
- Override reasoning
- Audit logging
- Automatic reranking after score updates

## Dashboard & Reports
- Futuristic Streamlit UI
- Ranked candidate table
- Candidate profile page
- Resume PDF preview
- Downloadable PDF reports

## Security & Guardrails
- Prompt injection sanitization
- File validation
- Safe file storage
- Audit trail logging
- Human supervision enforcement
- Structured JSON processing
- Hallucination mitigation

---

# System Architecture

```text
Job Description Upload
        ↓
JD Parsing
        ↓
Resume Upload
        ↓
Resume Parsing
        ↓
Candidate JSON Profiles
        ↓
Embedding Generation
        ↓
Semantic Similarity Matching
        ↓
Weighted Candidate Scoring
        ↓
AI Recommendation
        ↓
Human Recruiter Review
        ↓
Audit Logging
        ↓
Final Candidate Ranking
        ↓
PDF Report Generation
```

---

# Tech Stack

## Frontend
- Streamlit

## Backend
- Python

## NLP & AI
- SentenceTransformers
- Gemini API
- Cosine Similarity

## Resume Parsing
- PyMuPDF
- python-docx
- Regex-based section extraction

## Data Storage
- JSON-based architecture

## Reports
- ReportLab

## Security & Validation
- Pydantic
- Custom guardrails

---

# Project Structure

```text
HR_Assistant/
│
├── core/
│   ├── embeddings/
│   ├── jd_parser/
│   ├── resume_parser/
│   ├── scoring/
│   ├── pipeline/
│   └── llm/
│
├── frontend/
│   ├── pages/
│   ├── styles/
│   └── utils/
│
├── utils/
│   ├── prompt_guardrails.py
│   ├── audit_guardrails.py
│   ├── file_guardrails.py
│   ├── toxicity_guardrails.py
│   └── pii_guardrails.py
│
├── data/
│   ├── uploaded_resumes/
│   ├── parsed_resumes/
│   ├── scores/
│   ├── reports/
│   └── audit_logs.json
│
├── streamlit_app.py
├── requirements.txt
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone <repository_url>

cd HR_Assistant
```

---

# Create Virtual Environment

## Windows

```bash
python -m venv venv

venv\Scripts\activate
```

## Linux/Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
```

---

# Run Application

```bash
streamlit run frontend/streamlit_app.py
```

---

# Workflow

## Step 1
Upload Job Description

## Step 2
Upload Multiple Candidate Resumes

## Step 3
System automatically:
- Parses documents
- Generates embeddings
- Computes semantic similarity
- Calculates weighted scores
- Ranks candidates

## Step 4
Recruiter reviews:
- Candidate profile
- Resume preview
- AI-generated recommendation
- Dimension-wise scoring

## Step 5
Recruiter may:
- Override scores
- Add justification
- Approve/reject candidate

## Step 6
Generate downloadable PDF shortlist report

---

# Scoring Rubric

| Dimension | Weight |
|---|---|
| Skills Match | 30% |
| Experience Relevance | 25% |
| Education | 15% |
| Projects | 20% |
| Communication | 10% |

---

# Human-in-the-Loop Workflow

The system follows a Human-in-the-Loop (HITL) architecture where AI-generated recommendations are advisory rather than autonomous.

Recruiters can:
- Modify AI-generated scores
- Add override reasoning
- Approve/reject candidates
- Trigger automatic reranking

All manual interventions are logged in the audit trail system.

---

# Security & Guardrails

## Input Validation
- File type validation
- File size restrictions

## Prompt Injection Protection
- Sanitization of malicious prompts
- Blocked unsafe instructions

## Structured Output Validation
- JSON schema enforcement
- Controlled parsing pipeline

## Audit Logging
- Recruiter override tracking
- Timestamped decision history

## Safe AI Practices
- Human review enforcement
- Fallback scoring logic
- Reduced hallucination risk

---

# Future Improvements

- LinkedIn profile ingestion
- FAISS vector database integration
- Advanced LLM reasoning
- Multi-recruiter collaboration
- Interview recommendation engine
- Analytics dashboard
- Cloud deployment

---

# Sample Use Cases

- HR Resume Screening
- Applicant Tracking Systems (ATS)
- Internship Shortlisting
- Campus Recruitment
- AI Recruitment Automation
- Resume Recommendation Systems

---

# Screenshots

Add your Streamlit dashboard screenshots here.

Example:

```text
assets/dashboard.png
assets/candidate_profile.png
```

---

# Author

Ayush Singhal

AI Enablement Internship Project

---

# License

This project is intended for educational and internship demonstration purposes.