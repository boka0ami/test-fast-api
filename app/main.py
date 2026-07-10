from fastapi import FastAPI
from app.repositories.db import Base, engine
from app.api import auth_controller, department_controller, student_controller, course_controller
from app.models import user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Clean Architecture API")

app.include_router(auth_controller.router)
app.include_router(department_controller.router)
app.include_router(student_controller.router)
app.include_router(course_controller.router)