"""
main.py
FastAPI backend for the AI Resume & Job Match Assistant.

Endpoints:
  POST /api/analyze
    multipart/form-data:
      resume: PDF file
      job_description: str
      company_name: str (optional)
      role_title: str (optional)
    -> full analysis: skill gaps, rewritten bullets, cover letter, why-fit answer

  GET /api/health
    -> basic liveness check
"""
import os

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import llm_service
import rag
from resume_parser import parse_resume

app = FastAPI(title="AI Resume & Job Match Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    if not os.getenv("ANTHROPIC_API_KEY"):
        print(
            "WARNING: ANTHROPIC_API_KEY is not set. Set it in a .env file "
            "before calling /api/analyze."
        )
    rag.seed_if_empty()


@app.get("/api/health")
def health():
    return {"status": "ok"}


class AnalyzeResponse(BaseModel):
    resume_bullets: list[str]
    matched_skills: list[str]
    missing_skills: list[str]
    nice_to_have_gaps: list[str]
    rewritten_bullets: list[dict]
    retrieved_examples: list[dict]
    cover_letter: str
    why_fit: str


@app.post("/api/analyze", response_model=AnalyzeResponse)
async def analyze(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    company_name: str = Form(""),
    role_title: str = Form(""),
):
    if resume.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Resume must be a PDF file.")
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="Job description is required.")

    file_bytes = await resume.read()

    try:
        parsed = parse_resume(file_bytes)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

    resume_text = parsed["raw_text"]
    bullets = parsed["bullets"]

    # 1. RAG: retrieve similar strong examples, grounded in the job description
    #    (so rewrites lean toward the vocabulary/impact style the role wants)
    retrieved = rag.retrieve_similar_examples(job_description, k=4)

    try:
        # 2. Skill gap analysis
        skills = llm_service.identify_missing_skills(resume_text, job_description)

        # 3. Bullet rewriting, grounded in RAG examples
        rewritten = llm_service.rewrite_bullets(bullets, job_description, retrieved)

        # 4. Cover letter
        cover_letter = llm_service.generate_cover_letter(
            resume_text, job_description, company_name, role_title
        )

        # 5. Why do you fit this role?
        why_fit = llm_service.answer_why_fit(resume_text, job_description)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM call failed: {e}")

    return AnalyzeResponse(
        resume_bullets=bullets,
        matched_skills=skills.get("matched_skills", []),
        missing_skills=skills.get("missing_skills", []),
        nice_to_have_gaps=skills.get("nice_to_have_gaps", []),
        rewritten_bullets=rewritten,
        retrieved_examples=retrieved,
        cover_letter=cover_letter,
        why_fit=why_fit,
    )
