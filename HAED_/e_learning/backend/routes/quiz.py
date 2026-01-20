from fastapi import APIRouter
from services.quizservices import generate_quiz
from models.schemas import QuizRequest

router = APIRouter()

@router.post("/quiz")
def generate_quiz_route(data: dict):
    return {"quiz": generate_quiz(data["topic"])}





@router.post("/generate")
def generate_quiz(req: QuizRequest):
    return {
        "quiz": [
            {
                "question": f"What is {req.topic}?",
                "options": {
                    "A": "Programming language",
                    "B": "Database",
                    "C": "Operating system",
                    "D": "Browser"
                },
                "answer": "A"
            },
            {
                "question": f"Why is {req.topic} popular?",
                "options": {
                    "A": "Easy syntax",
                    "B": "Slow speed",
                    "C": "Limited use",
                    "D": "No libraries"
                },
                "answer": "A"
            }
        ]
    }

