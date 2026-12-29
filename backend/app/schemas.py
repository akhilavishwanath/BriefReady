
from pydantic import BaseModel, Field
from typing import List


class AnalyzeRequest(BaseModel):
    project_description: str = Field(
        ...,
        min_length=20,
        description="Paste the client's original project request"
    )


class Requirement(BaseModel):
    text: str
    quote: str = ""


class VagueTerm(BaseModel):
    term: str
    explanation: str


class AnalyzeResponse(BaseModel):
    confirmed: List[Requirement]
    unclear: List[Requirement]
    missing: List[str]
    vague_terms: List[VagueTerm]
    deliverables: List[str]
    clarification_questions: List[str]
