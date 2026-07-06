from sqlalchemy import Column, Integer, String, Boolean
from app.repositories.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    email = Column(String(255), unique=True)
    username = Column(String(100), unique=True)
    password = Column(String(255))
    role = Column(String(50))  # ADMIN, TEACHER, STUDENT
    is_active = Column(Boolean, default=True)