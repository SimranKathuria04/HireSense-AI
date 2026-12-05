from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from app.parser import extract_text_from_pdf
from app.matcher import evaluate_candidate
import time

app = FastAPI(
    title="HireSense AI — Semantic Resume Screening Engine",
    description="Automated candidate-job matching API using dense vector embeddings.",
    version="1.0.0"
)

@app.get("/")
def health_check():
    return {"status": "online", "service": "HireSense AI"}

@app.post("/api/v1/screen-resume")
async def screen_resume(
    job_description: str = Form(...),
    resume: UploadFile = File(...)
):
    if not resume.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF resumes are supported.")

    start_time = time.perf_counter()
    pdf_bytes = await resume.read()
    resume_text = extract_text_from_pdf(pdf_bytes)

    if not resume_text.strip():
        raise HTTPException(status_code=422, detail="Could not extract readable text from PDF.")

    result = evaluate_candidate(resume_text, job_description)
    latency_ms = round((time.perf_counter() - start_time) * 1000, 2)

    return {
        "candidate_file": resume.filename,
        "processing_time_ms": latency_ms,
        "evaluation": result
    }