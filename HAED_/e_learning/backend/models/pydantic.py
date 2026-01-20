from pydantic import BaseModel
from datetime import datetime
from typing import Dict, List


class LearningRequest(BaseModel):
    topic: str
    language: str

class PracticeEvaluationRequest(BaseModel):
    topic: str
    questions: str
    answers: str

class QuizRequest(BaseModel):
    topic: str


class QuizQuestion(BaseModel):
    question: str
    options: Dict[str, str]
    answer: str



class QuizRequest(BaseModel):
    topic: str


