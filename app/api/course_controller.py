# api/courses.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.repositories.db import get_db
from app.models.course import Course
from app.models.department import Department
from app.api.user_access import require_role

router = APIRouter(
    prefix="/courses",
    tags=["Courses"])

class CourseCreate(BaseModel):
    name: str
    code: str
    department_id: int

class CourseResponse(BaseModel):
    id: int
    name: str
    code: str
    department_id: int

    class Config:
        from_attributes = True

@router.post("/", response_model=CourseResponse)
def create_course(
    course_data: CourseCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role("ADMIN"))
):
    # Check if course code already exists
    existing_course = db.query(Course).filter(Course.code == course_data.code).first()
    if existing_course:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course code already exists"
        )

    # Check if department exists
    department = db.query(Department).filter(Department.id == course_data.department_id).first()
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found"
        )

    course = Course(
        name=course_data.name,
        code=course_data.code,
        department_id=course_data.department_id
    )
    db.add(course)
    db.commit()
    db.refresh(course)
    return course

@router.get("/", response_model=list[CourseResponse])
def get_all_courses(
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role("TEACHER"))
):
    courses = db.query(Course).all()
    return courses

@router.get("/{course_id}", response_model=CourseResponse)
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role("TEACHER"))
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    return course

@router.get("/department/{department_id}", response_model=list[CourseResponse])
def get_courses_by_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role("TEACHER"))
):
    # Check if department exists
    department = db.query(Department).filter(Department.id == department_id).first()
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found"
        )

    courses = db.query(Course).filter(Course.department_id == department_id).all()
    return courses

@router.delete("/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_role("ADMIN"))
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )

    db.delete(course)
    db.commit()
    return {"message": "Course deleted successfully"}