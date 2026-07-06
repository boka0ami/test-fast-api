from fastapi import FastAPI
from app.repositories.db import Base, engine
from app.api import auth_controller
from app.models import user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Clean Architecture API")

app.include_router(auth_controller.router)