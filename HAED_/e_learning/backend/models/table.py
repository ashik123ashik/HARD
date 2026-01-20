from sqlalchemy import Column, Integer, String, Text
from database import Base

class LearningContent(Base):
    __tablename__ = "learning_content"

    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String, index=True)
    language = Column(String)
    material = Column(Text)
    practice_questions = Column(Text)
