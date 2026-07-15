from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.student_model import StudentModel
from app.schemas.student_schema import StudentCreateDTO
from sqlalchemy.exc import SQLAlchemyError

def get_all_student(db: Session):
    return db.query(StudentModel).all()

def create_student(db: Session, student: StudentCreateDTO):
    try:
        new_student = StudentModel(
            name = student.name,
            age = student.age
        )
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return new_student
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi database không xác định!")