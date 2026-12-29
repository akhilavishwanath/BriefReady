
from fastapi import FastAPI
from app.schemas import AnalyzeRequest, AnalyzeResponse
from app.analyzer import (
    detect_vague_terms,
    extract_requirements,
    detect_missing_information,
    generate_clarification_questions,
    generate_deliverables,
    verify_quotes
)

app = FastAPI(
    title="BriefReady API",
    description="AI-powered Project Clarification Assistant",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to BriefReady API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze_request(request: AnalyzeRequest):

    description = request.project_description
    confirmed, unclear = extract_requirements(description)
    confirmed = verify_quotes(description, confirmed)
    unclear = verify_quotes(description, unclear)
    missing = detect_missing_information(description)

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "vague_terms": detect_vague_terms(description),
        "deliverables": generate_deliverables(description),
        "clarification_questions": generate_clarification_questions(
            missing,
            detect_vague_terms(description)
        )
    }