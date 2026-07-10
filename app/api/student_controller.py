from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.repositories.db import get_db
from app.services.student_service import create, get_students, get_student, update_student, delete_student
from app.models.student import Student

router = APIRouter(
    prefix="/students",
    tags=["Students"]
    )

class StudentDto(BaseModel):
    name:str
    code:str

class StudentResponse(BaseModel):
    id:int
    name: str
    code: str

@router.post("", response_model=StudentResponse)
def create_student(student: StudentDto, db: Session = Depends(get_db)):
    existing_student = create(
        db=db,
        name=student.name,
        code=student.code
    )
    if not existing_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student already exists"
        )
    return existing_student

#get all Students
@router.get("", response_model=list[StudentResponse])
def get_all_student(db: Session = Depends(get_db)):
    students = get_students(db=db)
    return students

#get Student by id
@router.get("/{id}", response_model=StudentResponse)
def get_student_by_id(id:int, db: Session = Depends(get_db)):
    """
    Get student by id.
    
    Args:
        id: Description of id.
    
    Example:
        >>> get_student_by_id(id="example_id")
    """
    student = get_student(
        db=db,
        id=id
    )
    return student

#update Student
@router.put("/{id}", response_model=StudentResponse)
def update_student_by_id(id: int, studentDto: StudentDto, db: Session = Depends(get_db)):
    student = update_student(
        db=db,
        id=id,
        name=studentDto.name,
        code=studentDto.code
    )
    return student

#delete Student
@router.delete("/{id}")
def delete_student_by_id(id:int, db: Session = Depends(get_db)):
    message = delete_student(
        db=db,
        id=id
    )
    return message
