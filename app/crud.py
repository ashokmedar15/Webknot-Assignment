from sqlalchemy.orm import Session
from sqlalchemy import func
from .models import College, Event, Student, Registration, Attendance, Feedback
from .schemas import CollegeCreate, EventCreate, StudentCreate, RegistrationCreate, AttendanceCreate, FeedbackCreate
from typing import Optional

def create_college(db: Session, college: CollegeCreate):
    db_college = College(**college.dict())
    db.add(db_college)
    db.commit()
    db.refresh(db_college)
    return db_college

def create_event(db: Session, event: EventCreate):
    db_event = Event(**event.dict())
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def create_student(db: Session, student: StudentCreate):
    db_student = Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def create_registration(db: Session, registration: RegistrationCreate):
    existing = db.query(Registration).filter(
        Registration.student_id == registration.student_id,
        Registration.event_id == registration.event_id
    ).first()
    if existing:
        raise ValueError("Duplicate registration")
    db_reg = Registration(**registration.dict())
    db.add(db_reg)
    db.commit()
    db.refresh(db_reg)
    return db_reg

def mark_attendance(db: Session, attendance: AttendanceCreate):
    db_att = db.query(Attendance).filter(
        Attendance.registration_id == attendance.registration_id
    ).first()
    if not db_att:
        db_att = Attendance(registration_id=attendance.registration_id, checked_in=True)
        db.add(db_att)
    else:
        db_att.checked_in = True
    db.commit()
    db.refresh(db_att)
    return db_att

def create_feedback(db: Session, feedback: FeedbackCreate):
    db_fb = Feedback(**feedback.dict())
    db.add(db_fb)
    db.commit()
    db.refresh(db_fb)
    return db_fb

# Reports
def get_total_registrations(db: Session, event_id: int):
    return db.query(Registration).filter(Registration.event_id == event_id).count()

def get_attendance_percentage(db: Session, event_id: int):
    total_regs = get_total_registrations(db, event_id)
    if total_regs == 0:
        return 0
    attended = db.query(Attendance).join(Registration).filter(
        Registration.event_id == event_id,
        Attendance.checked_in == True
    ).count()
    return (attended / total_regs) * 100

def get_average_feedback(db: Session, event_id: int):
    avg = db.query(func.avg(Feedback.rating)).join(Attendance).join(Registration).filter(
        Registration.event_id == event_id,
        Feedback.rating.isnot(None)
    ).scalar()
    return avg or 0

def get_event_popularity(db: Session, event_type: Optional[str] = None):
    query = db.query(
        Event.id, Event.name, func.count(Registration.id).label("reg_count")
    ).join(Registration, isouter=True).filter(Event.status == "active")
    if event_type:
        query = query.filter(Event.type == event_type)
    return query.group_by(Event.id).order_by(func.count(Registration.id).desc()).all()

def get_student_participation(db: Session, student_id: int):
    return db.query(Attendance).join(Registration).filter(
        Registration.student_id == student_id,
        Attendance.checked_in == True
    ).count()

def get_top_active_students(db: Session):
    return db.query(
        Student.id, Student.name, func.coalesce(func.count(Attendance.id), 0).label("att_count")
    ).select_from(Student).join(Registration, isouter=True).join(Attendance, isouter=True).group_by(
        Student.id
    ).order_by(func.coalesce(func.count(Attendance.id), 0).desc()).limit(3).all()

