from fastapi import APIRouter
from services.practiceservices import evaluate_practice_answers
import json

router = APIRouter()

@router.post("/evaluate")
def evaluate_answers(data: dict):
    result = evaluate_practice_answers(
        data["topic"],
        data["questions"],
        data["answers"]
    )

    return result