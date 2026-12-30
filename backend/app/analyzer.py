
import re


VAGUE_TERMS = {
    "modern": "The design style or visual requirements are not defined.",
    "quickly": "The expected completion timeline is not specified.",
    "as soon as possible": "A specific project deadline is not provided.",
    "simple": "The expected level of functionality and simplicity is unclear.",
    "user-friendly": "Usability and user experience expectations are not defined.",
    "attractive": "The expected visual appearance is subjective.",
    "professional": "The required design standards are not specified.",
    "easy to use": "Navigation and usability expectations are unclear.",
    "high quality": "Quality standards and acceptance criteria are not specified.",
    "fast": "Expected performance and response time are not defined.",
    "secure": "Specific security requirements are not mentioned.",
    "many users": "The expected number of users is not specified.",
    "some features": "The specific required features are not identified.",
    "etc": "The complete list of requirements is not specified.",
    "good design": "The expected design style and visual standards are unclear.",
    "responsive": "Supported devices and screen sizes are not fully specified.",
    "scalable": "Expected growth and scalability requirements are not defined."
}


def contains_any(text, patterns):
    return any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)


def detect_vague_terms(description: str):
    detected_terms = []

    for term, explanation in VAGUE_TERMS.items():
        pattern = r"(?<!\w)" + re.escape(term) + r"(?!\w)"

        if re.search(pattern, description, re.IGNORECASE):
            detected_terms.append({
                "term": term,
                "explanation": explanation
            })

    return detected_terms


def extract_requirements(description: str):
    sentences = re.split(r"(?<=[.!?])\s+", description.strip())

    confirmed = []
    unclear = []

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        vague_found = [
            term for term in VAGUE_TERMS
            if re.search(
                r"(?<!\w)" + re.escape(term) + r"(?!\w)",
                sentence,
                re.IGNORECASE
            )
        ]

        if vague_found:
            unclear.append({
                "text": sentence,
                "quote": sentence
            })
        else:
            confirmed.append({
                "text": sentence,
                "quote": sentence
            })

    return confirmed, unclear


def detect_missing_information(description: str):
    text = description.lower()

    budget_patterns = [
        r"(?:₹|rs\.?|inr|\$)\s*[\d,]+(?:\.\d+)?",
        r"\b[\d,]+(?:\.\d+)?\s*(?:rupees|inr|usd|dollars)\b",
        r"\bbudget\s*(?:of|is|:)?\s*(?:₹|rs\.?|inr|\$)?\s*[\d,]+",
        r"\bunder\s*(?:₹|rs\.?|inr|\$)?\s*[\d,]+"
    ]

    deadline_patterns = [
        r"\bby\s+(?:next\s+)?(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
        r"\bwithin\s+\d+\s+(?:days?|weeks?|months?)\b",
        r"\b(?:deadline|due date|delivery date)\s*(?:is|:)?\s*\w+",
        r"\bcomplete(?:d)?\s+by\s+\w+",
        r"\bdeliver\s+by\s+\w+",
        r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b",
        r"\b\d{1,2}\s+(?:jan|january|feb|february|mar|march|apr|april|may|jun|june|jul|july|aug|august|sep|september|oct|october|nov|november|dec|december)\b"
    ]

    audience_patterns = [
        r"\bfor\s+(?:college\s+)?students\b",
        r"\bfor\s+(?:school\s+)?children\b",
        r"\bfor\s+customers\b",
        r"\bfor\s+patients\b",
        r"\bfor\s+teachers\b",
        r"\bfor\s+developers\b",
        r"\bfor\s+business(?:es)?\b",
        r"\bfor\s+professionals\b",
        r"\btarget audience\b",
        r"\bintended for\b",
        r"\bused by\b",
        r"\bdesigned for\b"
    ]

    # A generic mention of "features" does not count as a feature list.
    feature_patterns = [
        r"\blogin\b", r"\bsign[- ]?up\b", r"\bregistration\b",
        r"\bpayment\b", r"\bcheckout\b", r"\bshopping cart\b",
        r"\bproduct listings?\b", r"\bproduct search\b",
        r"\bsearch functionality\b", r"\bbooking\b",
        r"\btracking\b", r"\bdashboard\b", r"\bnotifications?\b",
        r"\breviews?\b", r"\buser profiles?\b", r"\badmin panel\b",
        r"\bcontact form\b", r"\bappointments?\b",
        r"\bfeatures?\s+(?:include|such as|like)\s+\w+"
    ]

    design_patterns = [
        r"\bcolour scheme\b", r"\bcolor scheme\b",
        r"\bcolou?r palette\b", r"\bbranding\b",
        r"\bdesign reference\b", r"\bdesign inspiration\b",
        r"\bminimalist\b", r"\bminimal\b", r"\bmaterial design\b",
        r"\bdark theme\b", r"\blight theme\b",
        r"\b(?:blue|green|red|black|white|purple|orange)\s+(?:theme|colour|color)\b"
    ]

    technology_patterns = [
        r"\bpython\b", r"\bjavascript\b", r"\btypescript\b",
        r"\breact\b", r"\bangular\b", r"\bvue\b",
        r"\bnode\.?js\b", r"\bfastapi\b", r"\bdjango\b",
        r"\bflutter\b", r"\breact native\b",
        r"\bmysql\b", r"\bpostgresql\b", r"\bmongodb\b",
        r"\bsqlite\b", r"\btechnology stack\b",
        r"\btech stack\b", r"\bframework\b",
        r"\bprogramming language\b", r"\bdatabase\b"
    ]

    required_information = [
        ("Project budget", budget_patterns),
        ("Project deadline", deadline_patterns),
        ("Target audience", audience_patterns),
        ("Required features", feature_patterns),
        ("Design preferences", design_patterns),
        ("Technology requirements", technology_patterns)
    ]

    missing = []

    for field, patterns in required_information:
        if not contains_any(text, patterns):
            missing.append(field)

    return missing


def generate_clarification_questions(missing: list, vague_terms: list):
    question_mapping = {
        "Project budget":
            "What is the expected project budget or budget range?",
        "Project deadline":
            "What specific date or timeframe should the project be completed by?",
        "Target audience":
            "Who are the primary users or target audience for this project?",
        "Required features":
            "Which specific features and functions are essential for the project?",
        "Design preferences":
            "Do you have preferred colours, branding guidelines, design references, or visual examples?",
        "Technology requirements":
            "Do you have preferred programming languages, frameworks, or databases?"
    }

    vague_question_mapping = {
        "modern":
            "Can you share a design reference or describe the visual style you expect?",
        "quickly":
            "What specific completion date or timeframe do you expect?",
        "as soon as possible":
            "What is the latest acceptable project delivery date?",
        "simple":
            "What level of functionality and simplicity do you expect?",
        "user-friendly":
            "What usability or navigation expectations should the interface meet?",
        "attractive":
            "Can you provide examples of the visual appearance you prefer?",
        "professional":
            "Are there specific professional design standards or brand guidelines to follow?",
        "easy to use":
            "Which navigation and usability requirements are important?",
        "high quality":
            "What quality standards or acceptance criteria should the project meet?",
        "fast":
            "What page-loading or response-time target should the system meet?",
        "secure":
            "Are there specific security, authentication, or data-protection requirements?",
        "many users":
            "How many simultaneous users should the system support?",
        "some features":
            "Which exact features should be included?",
        "etc":
            "Can you specify the remaining required items?",
        "good design":
            "What design style, colours, or visual references do you prefer?",
        "responsive":
            "Which devices and screen sizes must be supported?",
        "scalable":
            "What expected user growth or traffic should the system handle?"
    }

    questions = []

    for item in missing:
        question = question_mapping.get(item)
        if question:
            questions.append(question)

    # Avoid asking the same question twice.
    existing = {q.lower() for q in questions}

    for item in vague_terms:
        term = item["term"]
        question = vague_question_mapping.get(term)

        if question and question.lower() not in existing:
            questions.append(question)
            existing.add(question.lower())

    return questions


def generate_deliverables(description: str):
    text = description.lower()

    deliverables = [
        "Prepare and document the project requirements",
        "Confirm project scope and assumptions"
    ]

    project_types = [
        (
            ["restaurant", "food ordering", "food delivery"],
            "Define restaurant menu, ordering and contact requirements"
        ),
        (
            ["e-commerce", "ecommerce", "online store", "shopping website"],
            "Define product catalogue, shopping cart and checkout workflow"
        ),
        (
            ["portfolio", "personal website"],
            "Define portfolio sections, content and presentation requirements"
        ),
        (
            ["mobile app", "mobile application"],
            "Define mobile application screens and navigation workflow"
        ),
        (
            ["school", "college", "education", "learning platform"],
            "Define educational content and student-user workflows"
        )
    ]

    for keywords, deliverable in project_types:
        if any(keyword in text for keyword in keywords):
            deliverables.append(deliverable)
            break

    feature_mapping = {
        "login": "Specify login and authentication workflow",
        "registration": "Define user registration and account creation workflow",
        "payment": "Define payment processing and checkout workflow",
        "shopping cart": "Document shopping cart and order workflow",
        "product": "Document product listing and catalogue requirements",
        "booking": "Define booking and reservation workflow",
        "tracking": "Specify tracking functionality and status updates",
        "dashboard": "Define dashboard layout and information requirements",
        "search": "Specify search functionality and filtering requirements",
        "notification": "Define notification and alert functionality",
        "contact": "Specify contact and communication requirements",
        "menu": "Document menu structure and item details",
        "review": "Define customer review and feedback functionality",
        "chat": "Define messaging and communication functionality",
        "admin": "Specify administrator roles and management permissions"
    }

    for keyword, deliverable in feature_mapping.items():
        if re.search(r"\b" + re.escape(keyword) + r"\b", text):
            deliverables.append(deliverable)

    if re.search(r"\b(?:fast|quick|performance|many users|scalable)\b", text):
        deliverables.append(
            "Define performance and scalability expectations"
        )

    if re.search(r"\bsecure\b|\bsecurity\b", text):
        deliverables.append(
            "Define security and data-protection requirements"
        )

    deliverables.append(
        "Define testing, validation and acceptance criteria"
    )

    return list(dict.fromkeys(deliverables))


def verify_quotes(description: str, requirements: list):
    verified_requirements = []

    for requirement in requirements:
        if not isinstance(requirement, dict):
            continue

        quote = requirement.get("quote", "")

        if isinstance(quote, str) and quote.strip() and quote in description:
            verified_requirements.append(requirement)

    return verified_requirements
