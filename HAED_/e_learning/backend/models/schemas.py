from pydantic import BaseModel

class QuizRequest(BaseModel):
    topic: str


class LearningRequest(BaseModel):
    topic: str
    language: str
