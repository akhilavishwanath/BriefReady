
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
    "scalable": "The expected growth and scalability requirements are not defined.",
    "as soon as possible": "The exact project completion date or deadline needs clarification.",
    "urgent": "The required completion date and urgency level are not defined.",
    "immediately": "The exact expected start or completion date needs clarification.",
    "quick": "The expected completion timeline or performance requirement is not clearly defined.",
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
            r"\bbudget\b",
            r"\bcost\b",
            r"\bprice\b",
            r"\b₹\s*[\d,]+",
            r"\brs\.?\s*[\d,]+",
            r"\binr\s*[\d,]+",
            r"\$\s*[\d,]+",
            r"\b\d[\d,]*\s*(?:rupees|inr)\b"
        ],

        "Project deadline": [
            r"\bdeadline\b",
            r"\bdue date\b",
            r"\bdelivery date\b",
            r"\bdeliver by\b",
            r"\bcomplete by\b",
            r"\bby next week\b",
            r"\bby monday\b",
            r"\bby friday\b",
            r"\bwithin \d+ days?\b",
            r"\bwithin \d+ weeks?\b",
            r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b",
            r"\b\d{1,2}\s+(?:jan|january|feb|february|mar|march|apr|april|may|jun|june|jul|july|aug|august|sep|september|oct|october|nov|november|dec|december)\b"
        ],

        "Target audience": [
             r"\btarget audience\b",
             r"\btarget customers\b",
             r"\bintended for\b",
             r"\bdesigned for\b",
             r"\bused by\b",
             r"\bfor students\b",
             r"\bfor children\b",
             r"\bfor businesses\b",
             r"\bfor business owners\b",
             r"\bfor developers\b",
             r"\bfor teachers\b",
             r"\bfor patients\b",
             r"\bfor customers\b",
             r"\bfor professionals\b",
             r"\bfor college students\b",
             r"\bfor university students\b",
             r"\bfor school students\b",
             r"\bfor school children\b",
             r"\bfor young adults\b"
        ],


        "Required features": [
            r"\bfeatures?\b",
            r"\bfunctionality\b",
            r"\bpages?\b",
            r"\blogin\b",
            r"\bregistration\b",
            r"\bpayment\b",
            r"\bcheckout\b",
            r"\bsearch\b",
            r"\bdashboard\b",
            r"\bbooking\b",
            r"\btracking\b",
            r"\bnotifications?\b",
            r"\bmenu\b",
            r"\bcontact\b"
        ],

        "Design preferences": [
            r"\bdesign\b",
            r"\bstyle\b",
            r"\btheme\b",
            r"\bcolour\b",
            r"\bcolor\b",
            r"\blayout\b",
            r"\bvisual\b",
            r"\bdesign reference\b"
        ],

        "Technology requirements": [
            r"\btechnology\b",
            r"\btech stack\b",
            r"\bframework\b",
            r"\bprogramming language\b",
            r"\bdatabase\b",
            r"\bpython\b",
            r"\bjavascript\b",
            r"\breact\b",
            r"\bangular\b",
            r"\bvue\b",
            r"\bnode\.?js\b",
            r"\bfastapi\b",
            r"\bdjango\b",
            r"\bflutter\b",
            r"\breact native\b",
            r"\bmysql\b",
            r"\bpostgresql\b",
            r"\bmongodb\b"
        ]
    }

    missing = []

    for field, patterns in required_information.items():
        found = any(
            re.search(pattern, description_lower)
            for pattern in patterns
        )

        if not found:
            missing.append(field)

    return missing


def generate_clarification_questions(missing: list, vague_terms: list):
    question_mapping = {
    "Project budget": "What is your expected project budget?",
    "Project deadline": "When should the project be completed?",
    "Target audience": "Who is the intended target audience for this project?",
    "Required features": "Which specific features are essential for this project?",
    "Design preferences": "Do you have any preferred design style, colours, or visual references?",
    "Technology requirements": "Do you have any preferred programming languages, frameworks, or databases?"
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
        "scalable": "What level of future growth should the system support?",
        "as soon as possible": "What specific launch date or completion deadline do you require?",
        "urgent": "What is the exact deadline for this project?",
        "immediately": "When exactly should the project begin or be completed?",
        "quick": "What specific timeline or performance target do you expect?",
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

    # Project type detection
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

    elif any(word in description_lower for word in [
        "mobile app", "mobile application"
    ]):
        deliverables.append(
            "Define mobile application screens and navigation"
        )

    else:
        deliverables.append(
            "Identify and document project-specific deliverables"
        )

    # Feature-based deliverable detection
    feature_mapping = {
        "login": "Specify user login and authentication workflow",
        "registration": "Define user registration and account creation workflow",
        "payment": "Define payment processing and checkout workflow",
        "product": "Document product listing and catalogue requirements",
        "booking": "Define booking and reservation workflow",
        "tracking": "Specify tracking functionality and status updates",
        "dashboard": "Define dashboard layout and information requirements",
        "search": "Specify search functionality and filtering requirements",
        "notification": "Define notification and alert functionality",
        "contact": "Specify contact page and communication requirements",
        "menu": "Document menu structure and item details",
        "review": "Define customer review and feedback functionality"
    }

    for keyword, deliverable in feature_mapping.items():
        if keyword in description_lower:
            if deliverable not in deliverables:
                deliverables.append(deliverable)

    # Add general completion requirements
    deliverables.append(
        "Define project testing and acceptance criteria"
    )

    return deliverables


def verify_quotes(description: str, requirements: list):
    verified_requirements = []

    for requirement in requirements:
        quote = requirement.get("quote", "")

        if quote and quote in description:
            verified_requirements.append(requirement)

    return verified_requirements