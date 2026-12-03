from enum import Enum
from typing import Dict, List

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="Soulmate Compatibility API",
    description="A fun questionnaire that compares two people's relationship preferences.",
    version="1.0.0",
)


# Allow the static frontend to call this API. Restrict this to your frontend URL in production.
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False, allow_methods=["*"], allow_headers=["*"])


class LoveLanguage(str, Enum):
    words = "words"
    quality_time = "quality_time"
    acts_of_service = "acts_of_service"
    gifts = "gifts"
    physical_affection = "physical_affection"


class CoreValue(str, Enum):
    honesty = "honesty"
    kindness = "kindness"
    ambition = "ambition"
    family = "family"
    faith = "faith"
    respect = "respect"


class Lifestyle(str, Enum):
    quiet = "quiet"
    adventurous = "adventurous"
    social = "social"
    balanced = "balanced"


class Priority(str, Enum):
    education_career = "education_career"
    family = "family"
    personal_growth = "personal_growth"
    community = "community"
    creativity = "creativity"


class Answers(BaseModel):
    love_language: LoveLanguage
    core_value: CoreValue
    lifestyle: Lifestyle
    priority: Priority


class PersonProfile(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    answers: Answers


class CompatibilityRequest(BaseModel):
    person_one: PersonProfile
    person_two: PersonProfile


@app.get("/")
def home():
    return {
        "message": "Welcome to the Soulmate Compatibility API",
        "docs": "/docs",
        "note": "This tool compares preferences; it cannot identify a destined soulmate.",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/questions")
def questions():
    return {
        "love_language": [item.value for item in LoveLanguage],
        "core_value": [item.value for item in CoreValue],
        "lifestyle": [item.value for item in Lifestyle],
        "priority": [item.value for item in Priority],
    }


@app.post("/compatibility")
def calculate_compatibility(request: CompatibilityRequest):
    first = request.person_one
    second = request.person_two

    fields = ["love_language", "core_value", "lifestyle", "priority"]
    matches: List[str] = []
    differences: List[str] = []

    for field in fields:
        first_answer = getattr(first.answers, field)
        second_answer = getattr(second.answers, field)

        if first_answer == second_answer:
            matches.append(field)
        else:
            differences.append(field)

    score = round((len(matches) / len(fields)) * 100)

    if score == 100:
        interpretation = "You share all the preferences in this questionnaire."
    elif score >= 75:
        interpretation = "You have many preferences in common."
    elif score >= 50:
        interpretation = "You share some preferences and have areas to discuss."
    else:
        interpretation = "Your answers differ in several areas. That can be a useful starting point for conversation."

    return {
        "person_one": first.name,
        "person_two": second.name,
        "compatibility_score": score,
        "matching_areas": matches,
        "different_areas": differences,
        "interpretation": interpretation,
        "disclaimer": (
            "This score only compares the answers provided. It is not a scientific "
            "measure, does not identify a destined soulmate, and cannot predict "
            "whether a relationship will succeed. Communication, respect, and "
            "shared choices matter."
        ),
    }
