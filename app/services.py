from sqlalchemy.orm import Session
from sqlalchemy import func
import csv
from . import models
from .config import settings

class StudentService:
    """Сервис для работы со студентами"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_faculty(self, faculty: str):
        """Получить студентов по факультету"""
        return self.db.query(models.Student).filter(
            models.Student.faculty == faculty
        ).all()
    
    def get_unique_courses(self):
        """Получить список уникальных курсов"""
        return self.db.query(models.Student.course).distinct().all()
    
    def get_avg_grade_by_faculty(self, faculty: str):
        """Получить средний балл по факультету"""
        result = self.db.query(func.avg(models.Student.grade)).filter(
            models.Student.faculty == faculty
        ).scalar()
        return round(result, 2) if result else 0
    
    def get_low_grade_students(self, course: str, threshold: int = 30):
        """Получить студентов на курсе с оценкой ниже порога"""
        return self.db.query(models.Student).filter(
            models.Student.course == course,
            models.Student.grade < threshold
        ).all()
    
    def fill_from_csv(self):
        """Заполнить БД из CSV файла"""
        try:
            with open(settings.csv_file_path, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    student = models.Student(
                        name=row['name'],
                        faculty=row['faculty'],
                        course=row['course'],
                        grade=float(row['grade'])
                    )
                    self.db.add(student)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Ошибка при заполнении из CSV: {e}")
            self.db.rollback()
            return False
