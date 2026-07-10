from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.repositories.db import Base

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    code = Column(String)

    courses = relationship("Course", back_populates="department")