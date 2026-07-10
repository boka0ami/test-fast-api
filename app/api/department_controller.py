from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.repositories.db import get_db
from app.services.department_service import create, get_departments, get_department, update_department, delete_department
from app.models.department import Department
from app.api.user_access import require_role

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
    )

class DepartmentDto(BaseModel):
    name:str
    code:str

class DepartmentResponse(BaseModel):
    name: str
    code: str

@router.post("", response_model=DepartmentResponse)
def create_department(department: DepartmentDto, db: Session = Depends(get_db), current_user: dict = Depends(require_role("ADMIN"))):
    existing_department = create(
        db=db,
        name=department.name,
        code=department.code
    )
    if not existing_department:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Department already exists"
        )
    return existing_department

#get all departments
@router.get("", response_model=list[DepartmentResponse])
def get_all_department(db: Session = Depends(get_db), current_user: dict = Depends(require_role("USER"))):
    departments = get_departments(db=db)
    return departments

#get department by id
@router.get("/{id}", response_model=DepartmentResponse)
def get_department_by_id(id:int, db: Session = Depends(get_db), current_user: dict = Depends(require_role("STUDENT"))):
    department = get_department(
        db=db,
        id=id
    )
    return department

#update department
@router.put("/{id}", response_model=DepartmentResponse)
def update_department_by_id(id: int, departmentDto: DepartmentDto, db: Session = Depends(get_db)):
    department = update_department(
        db=db,
        id=id,
        name=departmentDto.name,
        code=departmentDto.code
    )
    return department

#delete department
@router.delete("/{id}")
def delete_department_by_id(id:int, db: Session = Depends(get_db)):
    message = delete_department(
        db=db,
        id=id
    )
    return message
