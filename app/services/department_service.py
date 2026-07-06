from sqlalchemy.orm import Session
from app.models.department import Department

#create department
def create(db: Session, name:str, code:str):
    #check if the department already exist
    existing_department = db.query(Department).filter(
        (Department.name == name) | (Department.code == code)
    ).first()
    if existing_department:
        return None
    
    #Create a new department
    new_department = Department(
        name=name,
        code=code
    )
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    return new_department

#get all departmetns
def get_departments(db: Session):
    departments = db.query(Department).all()
    return departments

#get department by id
def get_department(db: Session, id:int):
    department = db.get(Department, id)
    return department

#update department
def update_department(db: Session, id:int, name:str, code:str):
    department = db.get(Department, id)
    if not department:
        return None
    department.name = name
    department.code = code
    db.commit()
    db.refresh(department)
    return department

#delete department
def delete_department(db: Session, id:int):
    department = db.get(Department, id)
    if not department:
        return None
    db.delete(department)
    db.commit()
    return {"message": "Department deleted successfully"}