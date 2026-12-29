
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Load the backend .env file
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

# Read API key securely
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from the .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_ai_response(prompt: str) -> str:
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response")

    return response.text
