from pydantic import BaseModel, Field
from typing import List, Optional, Union, Dict

class Session(BaseModel):
    session_id: str
    marks: Union[str, float, int]
    time_taken: float # in minutes
    accuracy: float
    subject: str
    chapter: str
    total_questions: int
    correct_answers: int
    incorrect_answers: int

class Student(BaseModel):
    student_id: str
    name: str
    sessions: List[Session] = []

class Question(BaseModel):
    id: str
    question_text: str
    answer: str
    subject: str
    chapter: str
    difficulty: str
    topic: str

class DOSTStep(BaseModel):
    step_number: int
    dost_type: str
    target_subject: str
    target_chapter: str
    parameters: Dict
    question_ids: List[str]
    reasoning: str
    message: str

class RecommendationPlan(BaseModel):
    student_id: str
    plan: List[DOSTStep]
