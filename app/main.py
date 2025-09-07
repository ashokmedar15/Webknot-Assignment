from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from .crud import (create_college as crud_create_college,
                  create_event as crud_create_event,
                  create_student as crud_create_student,
                  create_registration as crud_create_registration,
                  mark_attendance as crud_mark_attendance,
                  create_feedback as crud_create_feedback,
                  get_total_registrations,
                  get_attendance_percentage,
                  get_average_feedback,
                  get_event_popularity,
                  get_student_participation,
                  get_top_active_students)
from .schemas import CollegeCreate, EventCreate, StudentCreate, RegistrationCreate, AttendanceCreate, FeedbackCreate
from typing import Optional

Base.metadata.create_all(bind=engine)  # Create tables on start

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/colleges/", response_model=dict)
def create_college_endpoint(college: CollegeCreate, db: Session = Depends(get_db)):
    return {"id": crud_create_college(db, college).id}

@app.post("/events/", response_model=dict)
def create_event_endpoint(event: EventCreate, db: Session = Depends(get_db)):
    return {"id": crud_create_event(db, event).id}

@app.post("/students/", response_model=dict)
def create_student_endpoint(student: StudentCreate, db: Session = Depends(get_db)):
    return {"id": crud_create_student(db, student).id}

@app.post("/registrations/", response_model=dict)
def create_registration_endpoint(registration: RegistrationCreate, db: Session = Depends(get_db)):
    try:
        return {"id": crud_create_registration(db, registration).id}
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@app.post("/attendances/")
def mark_attendance_endpoint(attendance: AttendanceCreate, db: Session = Depends(get_db)):
    return crud_mark_attendance(db, attendance)

@app.post("/feedbacks/")
def create_feedback_endpoint(feedback: FeedbackCreate, db: Session = Depends(get_db)):
    return crud_create_feedback(db, feedback)

@app.get("/reports/registrations/{event_id}")
def report_registrations_endpoint(event_id: int, db: Session = Depends(get_db)):
    return {"total_registrations": get_total_registrations(db, event_id)}

@app.get("/reports/attendance_percentage/{event_id}")
def report_attendance_percentage_endpoint(event_id: int, db: Session = Depends(get_db)):
    return {"attendance_percentage": get_attendance_percentage(db, event_id)}

@app.get("/reports/average_feedback/{event_id}")
def report_average_feedback_endpoint(event_id: int, db: Session = Depends(get_db)):
    return {"average_feedback": get_average_feedback(db, event_id)}

@app.get("/reports/event_popularity")
def report_event_popularity_endpoint(type: Optional[str] = None, db: Session = Depends(get_db)):
    results = get_event_popularity(db, type)
    return [{"event_id": r[0], "name": r[1], "reg_count": r[2]} for r in results]

@app.get("/reports/student_participation/{student_id}")
def report_student_participation_endpoint(student_id: int, db: Session = Depends(get_db)):
    return {"attended_events": get_student_participation(db, student_id)}

@app.get("/reports/top_active_students")
def report_top_active_students_endpoint(db: Session = Depends(get_db)):
    results = get_top_active_students(db)
    return [{"student_id": r[0], "name": r[1], "attended_count": r[2]} for r in results]