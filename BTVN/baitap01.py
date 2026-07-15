from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

# 1. Bảng trung gian cho quan hệ Nhiều - Nhiều (Student - Course)
student_course = Table(
    "student_course", 
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

# 2. Khai báo các Model
class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    # Quan hệ 1-N với Student
    students = relationship("Student", back_populates="department")


class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    
    # Khóa ngoại trỏ về Department
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="students")
    
    # Quan hệ 1-1 với Profile
    profile = relationship("Profile", back_populates="student", uselist=False)
    
    # Quan hệ N-N với Course
    courses = relationship("Course", secondary=student_course, back_populates="students")


class Profile(Base):
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    
    # Khóa ngoại liên kết 1-1 với Student
    student_id = Column(Integer, ForeignKey("students.id"))
    student = relationship("Student", back_populates="profile")


class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    # Quan hệ N-N với Student
    students = relationship("Student", secondary=student_course, back_populates="courses")



# Lỗi ở liên kết 1-1: chưa có uselist=False thì 1 student có thể liên kết với nhiều profile

# lỗi ở 1-N ở class Deparment: back_populates phải là thuộc tính mối quan hệ ở bảng Student chứ không phải tên cột

# Lỗi ở liên kết N-N là chưa có secondary=student_course để nó có thể hiểu là bảng này được khai báo là bảng trung gian của liên kết N-N