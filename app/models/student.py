from sqlalchemy import Column, Integer, String
from app.repositories.db import Base

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    code = Column(String)