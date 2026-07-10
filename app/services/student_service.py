from sqlalchemy.orm import Session
from app.models.student import Student

#create student
def create(db: Session, name:str, code:str):
    #check if the student already exist
    existing_student = db.query(Student).filter(
        (Student.name == name) | (Student.code == code)
    ).first()
    if existing_student:
        return None
    
    #Create a new student
    new_student = Student(
        name=name,
        code=code
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

#get all departmetns
def get_students(db: Session):
    students = db.query(Student).all()
    return students

#get student by id
def get_student(db: Session, id:int):
    student = db.get(Student, id)
    return student

#update student
def update_student(db: Session, id:int, name:str, code:str):
    student = db.get(Student, id)
    if not student:
        return None
    student.name = name
    student.code = code
    db.commit()
    db.refresh(student)
    return student

#delete student
def delete_student(db: Session, id:int):
    student = db.get(Student, id)
    if not student:
        return None
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}