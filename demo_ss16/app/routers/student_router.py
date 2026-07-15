from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db, Base, engine
from app.models.student_model import StudentModel
import app.servies.student_services as student_services
from app.schemas.student_schema import StudentCreateDTO

student_router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

# Viết API bên trong router
@student_router.get("/")
def get_all_students(db: Session = Depends(get_db)):
    return {
        "message": "Lấy dữ liệu thành công!",
        "data": student_services.get_all_student(db)
    }

@student_router.post("/")
def create_student(student: StudentCreateDTO, db: Session = Depends(get_db)):
    new_student = student_services.create_student(db, student)
    return {
        "message": "Thêm dữ liệu thành công!",
        "data": new_student
    }