import re
import logging
from fastapi import FastAPI, HTTPException
from app.schemas import AnalyzeRequest, AnalyzeResponse
from app.ai_service import analyze_with_ai
from app.analyzer import (
    detect_vague_terms,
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

def clean_clarification_questions(questions):
    cleaned = []
    seen_categories = set()

    question_categories = {
        "budget": [
            "budget", "cost", "price", "spend"
        ],
        "deadline": [
            "deadline", "completion date", "timeframe",
            "timeline", "completed", "completion",
            "when should", "finish by"
        ],
        "design_ux": [
            "design", "colour", "color", "visual",
            "theme", "usability", "user-friendly",
            "navigation", "user experience", "workflow"
        ],
        "features": [
            "features", "functionality", "functions"
        ],
        "technology": [
            "technology", "framework", "database",
            "programming language"
        ],
        "platform": [
            "ios", "android", "operating system",
            "mobile platforms"
        ],
        "audience": [
            "target audience", "students", "users"
        ]
    }

    for question in questions:
        normalized = re.sub(
            r"\s+", " ", question.lower()
        ).strip()

        category = None

        for name, keywords in question_categories.items():
            if any(keyword in normalized for keyword in keywords):
                category = name
                break

        if category:
            if category not in seen_categories:
                cleaned.append(question)
                seen_categories.add(category)
        elif normalized not in seen_categories:
            cleaned.append(question)
            seen_categories.add(normalized)

    return cleaned



@app.post("/analyze", response_model=AnalyzeResponse)
def analyze_request(request: AnalyzeRequest):

    description = request.project_description

    try:
        # Step 1: Get AI-powered analysis
        ai_result = analyze_with_ai(description)

    except Exception as error:
        logging.exception("Gemini AI analysis failed")

        raise HTTPException(
        status_code=502,
        detail="AI analysis failed. Please try again."
    ) from error

    # Step 2: Verify AI-generated quotes
    confirmed = verify_quotes(
        description,
        ai_result["confirmed"]
    )

    unclear = verify_quotes(
        description,
        ai_result["unclear"]
    )

    # Step 3: Detect vague terms using Python
    vague_terms = detect_vague_terms(description)

    # Step 4: Detect missing information using Python
    missing = detect_missing_information(description)

    # Step 5: Generate rule-based questions
    rule_questions = generate_clarification_questions(
        missing,
        vague_terms
    )

    # Step 6: Combine AI and rule-based questions
    all_questions = (
        ai_result["clarification_questions"] + rule_questions
    )

    clarification_questions = clean_clarification_questions(
         all_questions
    )

    # Step 7: Combine deliverables
    rule_deliverables = generate_deliverables(description)

    deliverables = list(dict.fromkeys(
        ai_result["deliverables"] + rule_deliverables
    ))

    # Step 8: Return validated response
    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "vague_terms": vague_terms,
        "deliverables": deliverables,
        "clarification_questions": clarification_questions
    }
