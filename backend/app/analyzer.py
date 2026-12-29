
import re


VAGUE_TERMS = {
    "modern": "The design style or specific visual requirements are not defined.",
    "quickly": "The expected completion date or timeline is not specified.",
    "simple": "The expected level of functionality is not clearly explained.",
    "user-friendly": "Usability expectations and user experience requirements are not defined.",
    "attractive": "The expected visual appearance is subjective and needs clarification.",
    "professional": "The required design standards or professional expectations are not specified.",
    "easy to use": "The expected usability and navigation requirements are unclear.",
    "high quality": "The quality standards and acceptance criteria are not specified.",
    "fast": "The expected performance or response time is not defined.",
    "secure": "Specific security requirements and standards are not mentioned."
}


def detect_vague_terms(description: str):
    detected_terms = []

    for term, explanation in VAGUE_TERMS.items():
        pattern = r"\b" + re.escape(term) + r"\b"

        if re.search(pattern, description, re.IGNORECASE):
            detected_terms.append({
                "term": term,
                "explanation": explanation
            })

    return detected_terms


def extract_requirements(description: str):
    sentences = re.split(r'(?<=[.!?])\s+', description.strip())

    confirmed = []
    unclear = []

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        vague_found = []

        for term in VAGUE_TERMS:
            pattern = r"\b" + re.escape(term) + r"\b"

            if re.search(pattern, sentence, re.IGNORECASE):
                vague_found.append(term)

        if vague_found:
            unclear.append({
                "text": (
                    f"The meaning of {', '.join(vague_found)} "
                    "needs clarification."
                ),
                "quote": sentence
            })

        else:
            confirmed.append({
                "text": sentence,
                "quote": sentence
            })

    return confirmed, unclear


def detect_missing_information(description: str):
    description_lower = description.lower()

    required_information = {
        "Project budget": [
            "budget", "cost", "price", "₹", "rs."
        ],
        "Project deadline": [
            "deadline", "delivery date", "due date",
            "by monday", "by friday", "by next week"
        ],
        "Target audience": [
            "target audience", "customers", "users",
            "students", "children", "business owners"
        ],
        "Required features": [
            "features", "functionality", "menu page",
            "contact page", "login", "payment"
        ]
    }

    missing = []

    for field, keywords in required_information.items():
        if not any(
            keyword in description_lower
            for keyword in keywords
        ):
            missing.append(field)

    return missing

def generate_clarification_questions(missing: list):
    question_mapping = {
        "Project budget": "What is your expected project budget?",
        "Project deadline": "When should the project be completed?",
        "Target audience": "Who is the intended target audience for this project?",
        "Required features": "Which specific features are essential for this project?"
    }

    questions = []

    for item in missing:
        if item in question_mapping:
            questions.append(question_mapping[item])

    return questions

def generate_deliverables(description: str):
    description_lower = description.lower()

    deliverables = [
        "Prepare project requirements document",
        "Confirm project scope"
    ]

    if any(word in description_lower for word in [
        "restaurant", "food", "menu"
    ]):
        deliverables.append(
            "Define restaurant menu and contact page specifications"
        )

    elif any(word in description_lower for word in [
        "e-commerce", "ecommerce", "online store", "shopping"
    ]):
        deliverables.append(
            "Define product catalogue and shopping workflow"
        )

    elif any(word in description_lower for word in [
        "portfolio", "personal website"
    ]):
        deliverables.append(
            "Define portfolio sections and content requirements"
        )

    else:
        deliverables.append(
            "Identify and document project-specific deliverables"
        )

    return deliverables