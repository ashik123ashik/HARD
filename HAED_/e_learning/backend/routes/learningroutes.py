from fastapi import APIRouter
from services.learning import generate_learning_material,generate_practice_questions

router = APIRouter()

@router.post("/generate")
def generate_learning(data: dict):
    return {"material": generate_learning_material(data["topic"], data["language"]),
        "practice_questions": generate_practice_questions(data["topic"])
    }





@router.post("/generate")
def generate_learning(req:generate_learning_material):
    return {
        "material": f"Learning material for {req.topic} in {req.language}",
        "practice_questions": "1. What is it?\n2. Explain it."
    }
