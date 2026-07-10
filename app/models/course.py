from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.repositories.db import Base

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    code = Column(String(50))

    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="courses")