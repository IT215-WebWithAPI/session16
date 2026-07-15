from database import Base
from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship

# sstudent
class StudentModel(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)

    # Liên kết theo chiều xuôi (bản chính tới bảng chứa khóa ngoại)
    profile = relationship("ProfileModel", back_populates="student", uselist=False)


# profile
class ProfileModel(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    bio = Column(String(100), nullable=False)

    # Viết khóa ngoại cho bảng profile
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)

    # Liên kết theo chiều ngược
    student = relationship("StudentModel", back_populates="profile")

