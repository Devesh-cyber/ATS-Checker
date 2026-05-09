from fastapi import FastAPI, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from analyzer import analyze_resume, extract_text_from_file

app = FastAPI(title="ATS Resume Checker")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

ALLOWED_EXTENSIONS = {"pdf", "docx"}


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {})


@app.post("/analyze", response_class=HTMLResponse)
async def analyze(
    request: Request,
    resume_file: UploadFile = File(...),
    job_description: str = Form(...)
):
    error = None
    result = None
    filename = resume_file.filename or ""

    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if ext not in ALLOWED_EXTENSIONS:
        error = "Please upload a .pdf or .docx file."
    elif not job_description.strip():
        error = "Please enter the job description."
    else:
        try:
            file_bytes = await resume_file.read()
            resume_text = extract_text_from_file(file_bytes, filename)

            if not resume_text:
                error = "Could not extract text from the file. Make sure it's not a scanned image."
            else:
                result = analyze_resume(resume_text, job_description)

        except ValueError as e:
            error = str(e)
        except Exception as e:
            error = f"Something went wrong: {str(e)}"

    return templates.TemplateResponse(request, "index.html", {
        "result": result,
        "error": error,
        "job_description": job_description,
        "filename": filename
    })