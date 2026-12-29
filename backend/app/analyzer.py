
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
    "secure": "Specific security requirements and standards are not mentioned.",
    "many users": "The expected number of users or concurrent users is not specified.",
    "some features": "The specific features required have not been identified.",
    "etc": "The complete list of requirements is not specified.",
    "good design": "The expected design style and visual standards are unclear.",
    "responsive": "The supported screen sizes and devices are not specified.",
    "scalable": "The expected growth and scalability requirements are not defined."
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

    # Recognize common project types and explicitly named pages.
    requirement_pattern = (
    r"\b(?:web\s+app|mobile\s+app|website|application|system|platform)\b"
    r"|\b[A-Za-z][A-Za-z0-9'-]*\s+website\b"
    r"|\b[A-Za-z][A-Za-z0-9'-]*\s+page\b"
    )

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
            # Keep each vague term's original wording as evidence.
            for term in vague_found:
                match = re.search(
                    r"\b" + re.escape(term) + r"\b",
                    sentence,
                    re.IGNORECASE
                )

                if match:
                    unclear.append({
                        "text": f"The meaning of '{term}' needs clarification.",
                        "quote": match.group(0)
                    })

            # Extract concrete requirements separately.
            matches = re.finditer(
                requirement_pattern,
                sentence,
                re.IGNORECASE
            )

            for match in matches:
                requirement = match.group(0).strip()

                confirmed.append({
                    "text": requirement,
                    "quote": requirement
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
            "target audience",
            "target customers",
            "for students",
            "for children",
            "for business owners",
            "for developers",
            "for teachers",
            "for patients"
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

def generate_clarification_questions(missing: list, vague_terms: list):
    question_mapping = {
        "Project budget": "What is your expected project budget?",
        "Project deadline": "When should the project be completed?",
        "Target audience": "Who is the intended target audience for this project?",
        "Required features": "Which specific features are essential for this project?"
    }

    vague_question_mapping = {
        "modern": "What design style or visual theme do you prefer?",
        "quickly": "What is your expected project completion date?",
        "simple": "Which essential features and functions should be included?",
        "user-friendly": "What usability and navigation experience do you expect?",
        "attractive": "Can you describe the visual appearance you prefer?",
        "professional": "Are there any specific design standards or references to follow?",
        "easy to use": "What navigation and usability requirements should be followed?",
        "high quality": "What quality standards or acceptance criteria should be met?",
        "fast": "What response time or performance level do you expect?",
        "secure": "What security requirements should the system follow?",
        "many users": "How many concurrent users should the website support?",
        "some features": "Which specific features do you want included?",
        "etc": "Can you provide the complete list of required items?",
        "good design": "What design style and visual standards do you prefer?",
        "responsive": "Which devices and screen sizes must be supported?",
        "scalable": "What level of future growth should the system support?"
    }

    questions = []

    for item in missing:
        if item in question_mapping:
            questions.append(question_mapping[item])

    for item in vague_terms:
        term = item["term"]

        if term in vague_question_mapping:
            questions.append(vague_question_mapping[term])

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

def verify_quotes(description: str, requirements: list):
    verified_requirements = []

    for requirement in requirements:
        quote = requirement.get("quote", "")

        if quote and quote in description:
            verified_requirements.append(requirement)

    return verified_requirements