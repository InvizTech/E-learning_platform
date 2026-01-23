from pydantic import BaseModel
from typing import Dict, List


class Option(BaseModel):
    id: str
    text: str


class MCQOut(BaseModel):
    id: str
    subject: str
    topic: str
    question: str
    options: List[Option]
    difficulty: str = "medium"


class QuizSubmission(BaseModel):
    answers: Dict[str, str]  # {mcq_id: selected_option_id}