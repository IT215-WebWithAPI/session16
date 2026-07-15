from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db, Base, engine
from app.models.student_model import StudentModel, ProfileModel
from app.routers.student_router import student_router

app = FastAPI()

Base.metadata.create_all(bind = engine)

app.include_router(student_router)

@app.get("/")
def get_root(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "message": "Server đang khởi động. Đã kết nối thành công với database!"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Không thể kết nối!: {e}")
    



# Yêu cầu 1: Tạo bảng department (Chuyên ngành) liên kết với bảng student với mqh 1-N (1 khoa - N sinh viên)

# Yêu cầu 2: Tạo bảng course (Khóa học) liên kết với bảng Student với mqh N-N 