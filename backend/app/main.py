
import re
import logging

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import AnalyzeRequest, AnalyzeResponse
from app.ai_service import analyze_with_ai
from app.analyzer import (
    detect_vague_terms,
    detect_missing_information,
    generate_clarification_questions,
    generate_deliverables,
    verify_quotes,
)


app = FastAPI(
    title="BriefReady API",
    description="AI-powered Project Clarification Assistant",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
  allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://brief-ready-pearl-omega.vercel.app",
    "https://brief-ready-git-main-akhila-vishwanath-s-projects.vercel.app",
    "https://brief-ready-j3g14zm9g-akhila-vishwanath-s-projects.vercel.app",
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to BriefReady API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}




def clean_clarification_questions(questions, description=""):
    cleaned = []
    seen_categories = set()
    seen_questions = set()

    description_lower = description.lower()

    # Detect information already supplied or mentioned vaguely.
    supplied_categories = {
        "budget": bool(re.search(
            r"\b(budget|₹\s*\d+|rs\.?\s*\d+|inr\s*\d+)\b",
            description_lower,
        )),

        "deadline": bool(re.search(
            r"\b(deadline|timeline|timeframe|"
            r"within\s+\d+|by\s+\d{1,2}[/-]\d{1,2}|"
            r"complete by|finish by|due date|"
            r"as soon as possible|urgent|"
            r"immediately|quickly)\b",
            description_lower,
        )),

        "design": bool(re.search(
            r"\b(colour scheme|color scheme|brand guidelines|"
            r"design reference|specific design|design style|"
            r"attractive|modern|beautiful)\b",
            description_lower,
        )),

        "technology": bool(re.search(
            r"\b(react|angular|vue|django|fastapi|flask|"
            r"node\.js|python|java|mysql|mongodb|postgresql|"
            r"technology stack|tech stack)\b",
            description_lower,
        )),

        "audience": bool(re.search(
            r"\b(for|targeting|targeted at)\s+"
            r"(college students|students|customers|employees|"
            r"patients|teachers|children|businesses)\b",
            description_lower,
        )),

        "features": bool(re.search(
            r"\b(features?|functionalities|"
            r"important features|core features)\b",
            description_lower,
        )),

        "performance": bool(re.search(
            r"\b(fast|quick|high performance|"
            r"response time|loading speed)\b",
            description_lower,
        )),

        "usability": bool(re.search(
            r"\b(easy to use|user friendly|user-friendly|"
            r"simple to use|intuitive)\b",
            description_lower,
        )),
    }

    question_categories = {
        "budget": [
            "budget", "cost", "price", "spend"
        ],

        "deadline": [
            "deadline", "timeline", "timeframe",
            "completion date", "finish by", "delivery date",
            "delivery schedule", "launch date"
        ],

        "design": [
            "design", "colour", "color", "theme",
            "visual", "branding", "appearance"
        ],

        "technology": [
            "technology", "framework", "database",
            "programming language", "tech stack", "hosting"
        ],

        "audience": [
            "target audience", "intended users", "who will use"
        ],

        "features": [
            "features", "functionalities", "core functions",
            "what should the app include"
        ],

        "performance": [
            "performance", "loading speed", "response time",
            "speed benchmark", "scalability"
        ],

        "usability": [
            "usability", "navigation", "user experience",
            "easy to use", "user friendly"
        ],

        "payment": [
            "payment gateway", "payment method",
            "payment provider"
        ],

        "devices": [
            "devices", "screen sizes",
            "mobile", "desktop compatibility"
        ],

        "authentication": [
            "user account", "password recovery",
            "student verification", "account verification"
        ],
    }

    for question in questions:
        if not isinstance(question, str) or not question.strip():
            continue

        normalized = re.sub(
            r"[^a-z0-9\s]",
            "",
            question.lower(),
        )

        normalized = re.sub(
            r"\s+",
            " ",
            normalized,
        ).strip()

        if normalized in seen_questions:
            continue

        categories = [
            name
            for name, keywords in question_categories.items()
            if any(keyword in normalized for keyword in keywords)
        ]
                # Ignore questions about information already mentioned.
        # Exception: vague information still needs clarification.
        if any(
            supplied_categories.get(category, False)
            and category not in {
                "deadline",
                "design",
                "features",
                "performance",
                "usability",
            }
            for category in categories
        ):
            continue

        # Keep only one question per category.
        if any(
            category in seen_categories
            for category in categories
        ):
            continue

        seen_questions.add(normalized)
        seen_categories.update(categories)
        cleaned.append(question)

    return cleaned


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze_request(request: AnalyzeRequest):

    description = request.project_description.strip()

    if not description:
        raise HTTPException(
            status_code=400,
            detail="Please enter a project description.",
        )

    try:
        # Step 1: Get AI-powered analysis.
        ai_result = analyze_with_ai(description)

        if not isinstance(ai_result, dict):
            raise ValueError("Invalid AI response format")

        required_fields = [
            "confirmed",
            "unclear",
            "deliverables",
            "clarification_questions",
        ]

        for field in required_fields:
            if not isinstance(ai_result.get(field), list):
                raise ValueError(f"Invalid AI response field: {field}")

        # Step 2: Verify AI-generated quotes.
        confirmed = verify_quotes(
            description,
            ai_result["confirmed"],
        )

        unclear = verify_quotes(
            description,
            ai_result["unclear"],
        )

        # Step 3: Detect vague terms.
        vague_terms = detect_vague_terms(description)

        # Step 4: Detect missing information.
        missing = detect_missing_information(description)

        # Step 5: Generate rule-based questions.
        rule_questions = generate_clarification_questions(
            missing,
            vague_terms,
        )

        # Step 6: Combine and clean questions.
        all_questions = (
            ai_result["clarification_questions"]
            + rule_questions
        )

        clarification_questions = clean_clarification_questions(
            all_questions,
            description,
        )

        # Step 7: Combine deliverables.
        rule_deliverables = generate_deliverables(description)

        deliverables = list(dict.fromkeys(
            item
            for item in ai_result["deliverables"] + rule_deliverables
            if isinstance(item, str) and item.strip()
        ))

        # Step 8: Detect platform contradictions.
        description_lower = description.lower()

        mentions_android = "android" in description_lower
        mentions_ios = "ios" in description_lower

        has_platform_conflict = (
            mentions_android
            and mentions_ios
            and any(
                phrase in description_lower
                for phrase in [
                    "only android",
                    "android only",
                    "only for android",
                    "only on android",
                    "android devices only",
                    "only ios",
                    "ios only",
                    "only for ios",
                    "only on ios",
                    "ios devices only",
                ]
            )
        )

        if has_platform_conflict:
            platform_terms = [
                "android",
                "ios",
                "apk",
                "ipa",
                "installation file",
            ]

            deliverables = [
                item for item in deliverables
                if not any(
                    term in item.lower()
                    for term in platform_terms
                )
            ]

            deliverables.append(
                "Confirm the supported mobile platforms before preparing platform-specific deliverables"
            )

        # Step 9: Return validated response.
        return {
            "confirmed": confirmed,
            "unclear": unclear,
            "missing": missing,
            "vague_terms": vague_terms,
            "deliverables": deliverables,
            "clarification_questions": clarification_questions,
        }

    except HTTPException:
        raise

    except Exception:
        logging.exception("BriefReady analysis failed")

        raise HTTPException(
            status_code=502,
            detail="Unable to analyse this request. Please try again.",
        )
