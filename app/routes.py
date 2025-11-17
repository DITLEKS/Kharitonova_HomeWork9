from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import get_db
from .services import StudentService
from .schemas import StudentResponse

router = APIRouter(prefix="/api", tags=["students"])

@router.get("/students/faculty/{faculty}", response_model=list[StudentResponse])
def get_students_by_faculty(faculty: str, db: Session = Depends(get_db)):
    """Получить студентов по названию факультета"""
    service = StudentService(db)
    return service.get_by_faculty(faculty)

@router.get("/courses/unique")
def get_unique_courses(db: Session = Depends(get_db)):
    """Получить список уникальных курсов"""
    service = StudentService(db)
    courses = service.get_unique_courses()
    return {"courses": [c[0] for c in courses if c[0]]}

@router.get("/faculty/{faculty}/avg_grade")
def get_avg_grade_by_faculty(faculty: str, db: Session = Depends(get_db)):
    """Получить средний балл по факультету"""
    service = StudentService(db)
    avg = service.get_avg_grade_by_faculty(faculty)
    return {"faculty": faculty, "avg_grade": avg}

@router.get("/course/{course}/low_grade")
def get_low_grade_students(course: str, threshold: int = 30, db: Session = Depends(get_db)):
    """Получить студентов на курсе с оценкой ниже порога"""
    service = StudentService(db)
    students = service.get_low_grade_students(course, threshold)
    return [{"name": s.name, "grade": s.grade} for s in students]
