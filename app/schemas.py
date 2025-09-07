from pydantic import BaseModel
from datetime import date
from typing import Optional

class CollegeCreate(BaseModel):
    name: str

class EventCreate(BaseModel):
    name: str
    type: str
    date: date
    college_id: int

class StudentCreate(BaseModel):
    name: str
    college_id: int

class RegistrationCreate(BaseModel):
    student_id: int
    event_id: int

class AttendanceCreate(BaseModel):
    registration_id: int

class FeedbackCreate(BaseModel):
    attendance_id: int
    rating: int  # Assume 1-5, no validation

# For responses, use BaseModel if needed, but FastAPI handles dicts fine