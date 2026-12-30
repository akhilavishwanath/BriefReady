
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load backend environment variables
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

# Securely read Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from the .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"


def analyze_with_ai(description: str) -> dict:

    prompt = f"""
You are BriefReady, an AI-powered project clarification assistant.

Analyse the original client request below.

CLIENT REQUEST:
{description}

YOUR TASK:

1. Identify explicitly stated requirements.
2. Identify vague or ambiguous requirements.
3. Suggest relevant project deliverables.
4. Generate useful client clarification questions.

STRICT REQUIREMENT CLASSIFICATION:

- Confirmed requirements must be explicitly stated and sufficiently specific.
- Vague requirements must be classified as unclear.
- Never classify a vague requirement as confirmed.
- Do not invent features, technologies, budgets or deadlines.

GROUPING RULES:

- Group related vague terms that describe the same requirement.
- Do not create separate unclear entries for adjectives describing
  the same feature or project requirement.
- For example, "modern and simple mobile app" should be
  one unclear requirement, not two.
- Avoid duplicate or overlapping requirements.
- Preserve different requirements when they describe genuinely
  different features or functions.

QUOTE RULES:

- Every quote must be copied exactly from the original request.
- Never paraphrase or correct a quote.
- Each quote must be an exact substring of the original request.
- Use the shortest complete sentence or phrase that supports
  the requirement.
- Group related terms from the same sentence when appropriate.

DELIVERABLE RULES:

- Suggest only deliverables supported by the client request.
- Avoid repeating the same deliverable using different wording.
- Do not assume optional features.

CLARIFICATION QUESTION RULES:

- Ask specific, useful questions.
- Avoid repeated questions about the same topic.
- Combine related questions where appropriate.
- Ask about missing features, design, deadline, budget,
  technology and platform only when relevant.
- Do not ask the same question in different wording.

Return valid JSON only.

EXPECTED JSON FORMAT:

{{
    "confirmed": [
        {{
            "text": "Clearly stated requirement",
            "quote": "Exact original words"
        }}
    ],
    "unclear": [
        {{
            "text": "Grouped requirement needing clarification",
            "quote": "Exact original words"
        }}
    ],
    "deliverables": [
        "Relevant project deliverable"
    ],
    "clarification_questions": [
        "Specific question for the client"
    ]
}}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.1
        )
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response")

    try:
        result = json.loads(response.text)

    except json.JSONDecodeError as error:
        raise RuntimeError(
            "Gemini returned invalid JSON"
        ) from error

    required_fields = [
        "confirmed",
        "unclear",
        "deliverables",
        "clarification_questions"
    ]

    for field in required_fields:
        if field not in result or not isinstance(result[field], list):
            raise RuntimeError(
                f"Gemini response has an invalid '{field}' field"
            )

    # Validate requirement objects
    for field in ["confirmed", "unclear"]:
        for item in result[field]:
            if not isinstance(item, dict):
                raise RuntimeError(
                    f"Invalid requirement object in {field}"
                )

            if not isinstance(item.get("text"), str):
                raise RuntimeError(
                    f"Invalid requirement text in {field}"
                )

            if not isinstance(item.get("quote"), str):
                raise RuntimeError(
                    f"Invalid requirement quote in {field}"
                )

            if item["quote"] and item["quote"] not in description:
                raise RuntimeError(
                    f"AI generated a quote not found in original request: {item['quote']}"
                )

    return result
