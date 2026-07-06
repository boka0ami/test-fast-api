from sqlalchemy import Column, Integer, String
from app.repositories.db import Base

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    code = Column(String)