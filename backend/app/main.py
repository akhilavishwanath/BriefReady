
from fastapi import FastAPI
from app.schemas import AnalyzeRequest, AnalyzeResponse
from app.analyzer import detect_vague_terms, extract_requirements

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

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": [
            "Project budget",
            "Project deadline",
            "Target audience",
            "Required features"
        ],
        "vague_terms": detect_vague_terms(description),
        "deliverables": [
            "Prepare project requirements document",
            "Confirm project scope",
            "Finalize project timeline"
        ],
        "clarification_questions": [
            "What is the expected project budget?",
            "What is the required delivery date?",
            "Who is the target audience?",
            "Which features are essential?"
        ]
    }
