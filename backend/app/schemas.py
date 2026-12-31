
from pydantic import BaseModel, Field, field_validator
from typing import List


class AnalyzeRequest(BaseModel):
    project_description: str = Field(
        ...,
        min_length=20,
        max_length=10000,
        description="Paste the client's original project request"
    )

    @field_validator("project_description", mode="before")
    @classmethod
    def clean_project_description(cls, value):
        if isinstance(value, str):
            value = value.strip()
        return value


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
