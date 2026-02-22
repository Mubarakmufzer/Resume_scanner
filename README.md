# ResumeAI 🤖 — AI-Powered Resume Screening App

A full-stack web application that automatically screens and ranks resumes against a job description using NLP and machine learning.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)
![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF-orange?logo=scikit-learn)

---

## ✨ Features

- 📁 **Multi-resume upload** — PDF, DOCX, and TXT support
- 🤖 **AI Match Score** — TF-IDF cosine similarity scoring (0–100%)
- 🏆 **Auto Ranking** — Candidates sorted by match score
- ✅ **Skill Matching** — Detects 80+ skills across tech, cloud, data & soft skills
- 💡 **Skills to Add** — Shows exactly which skills each candidate needs to add
- 🎨 **Dark Glassmorphism UI** — Drag-and-drop upload, animated score rings

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/resume-scanner.git
cd resume-scanner
```

### 2. Create and activate a virtual environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python app.py
```

### 5. Open in browser
Go to **http://127.0.0.1:5000**

---

## 🧠 How It Works

| Step | What happens |
|---|---|
| Upload | Resumes parsed via PyPDF2 (PDF) / python-docx (DOCX) |
| Vectorize | TF-IDF converts text to numerical vectors |
| Score | Cosine similarity measures resume ↔ JD alignment |
| Rank | Candidates sorted highest → lowest match |
| Skills | Keyword match against 80+ skill database |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| ML / NLP | scikit-learn (TF-IDF + Cosine Similarity) |
| PDF Parsing | PyPDF2, python-docx |
| Frontend | HTML5, CSS3 (Glassmorphism), Vanilla JS |

---

## 📁 Project Structure

```
resume-scanner/
├── app.py              # Flask routes
├── resume_parser.py    # PDF/DOCX/TXT text extraction
├── scorer.py           # TF-IDF scoring + skill extraction
├── requirements.txt
├── templates/
│   ├── index.html      # Upload page
│   └── results.html    # Results dashboard
└── static/
    ├── css/style.css
    └── js/app.js
```

---

## 📄 License

MIT License — free to use and modify.
