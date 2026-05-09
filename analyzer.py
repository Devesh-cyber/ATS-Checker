import os
import io
import json
from groq import Groq
from dotenv import load_dotenv
from docx import Document
import fitz

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def extract_text_from_file(file_bytes: bytes, filename: str) -> str:
    ext = filename.rsplit(".", 1)[-1].lower()
    if ext == "pdf":
        pdf = fitz.open(stream=file_bytes, filetype="pdf")
        text = "".join(page.get_text() for page in pdf)
        pdf.close()
        return text.strip()
    elif ext == "docx":
        doc = Document(io.BytesIO(file_bytes))
        return "\n".join([p.text for p in doc.paragraphs]).strip()
    else:
        raise ValueError(f"Unsupported file type: .{ext}")


def analyze_resume(resume_text: str, job_description: str) -> dict:
    prompt = f"""
You are an expert ATS (Applicant Tracking System) analyst. Analyze the resume against the job description.

Return ONLY a valid JSON object with this exact structure (no markdown, no explanation):

{{
  "score": <integer 0-100>,
  "verdict": "<one short sentence on overall fit>",
  "summary": "<2-3 sentences explaining the score>",
  "sections": {{
    "keyword_match": <integer 0-100>,
    "skills_match": <integer 0-100>,
    "experience_relevance": <integer 0-100>,
    "formatting_quality": <integer 0-100>
  }},
  "matched_keywords": ["<keyword>", ...],
  "missing_keywords": ["<keyword>", ...],
  "suggestions": [
    "<actionable tip 1>",
    "<actionable tip 2>",
    "<actionable tip 3>",
    "<actionable tip 4>"
  ]
}}

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    raw = response.choices[0].message.content.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    return json.loads(raw)