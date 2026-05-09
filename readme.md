# ATS Resume Checker

An AI-powered ATS (Applicant Tracking System) resume analyzer built with **FastAPI**, **Groq (LLaMA 3.3)**, and **Jinja2**. Upload your resume as a `.pdf` or `.docx`, paste a job description, and get an instant compatibility score with actionable feedback.

## Features

- Upload resume in `.pdf` or `.docx` format
- Paste any job description
- Get an ATS score (0–100)
- Score breakdown — keyword match, skills match, experience relevance, formatting
- Matched and missing keywords
- Actionable suggestions to improve your resume
- Clean dark mode UI

## Tech Stack

| Layer     | Technology              |
|-----------|-------------------------|
| Backend   | FastAPI, Python 3.12    |
| AI        | Groq API (LLaMA 3.3 70B)|
| Frontend  | Jinja2, HTML, CSS       |
| Parsing   | PyMuPDF, python-docx    |

## Project Structure

```
ats-checker/
├── main.py               # FastAPI app and routes
├── analyzer.py           # Text extraction + Groq AI logic
├── templates/
│   └── index.html        # Jinja2 frontend template
├── static/
│   └── style.css         # Dark mode styling
├── .env                  # API keys (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/your-username/ats-checker.git
cd ats-checker
```

### 2. Create and activate virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

Create a `.env` file in the root:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get a free Groq API key at [console.groq.com](https://console.groq.com) — no billing required.

### 5. Run the server

```bash
uvicorn main:app --reload
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

## Usage

1. Click the upload box and select your resume (`.pdf` or `.docx`)
2. Paste the job description in the text area
3. Click **Analyze resume**
4. Review your ATS score, keyword gaps, and improvement tips

## Notes

- Scanned/image-based PDFs won't work — the resume must have selectable text
- The Groq free tier is generous but has rate limits; avoid rapid repeated requests

## License

MIT