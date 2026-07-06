from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from app.repositories.db import get_db
from app.services.auth_service import authenticate, register

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
    )

class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    name: str
    role: str = "USER"

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    name: str
    role: str
    is_active: bool

    class Config:
        orm_mode = True

@router.post("/login")
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    token = authenticate(db, username=user_data.username, password=user_data.password)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    return {"access_token": token}

@router.post("/register", response_model=UserResponse)
def user_registration(user_data: UserRegister, db: Session = Depends(get_db)):
    existing_user = register(
        db=db,
        username=user_data.username,
        email=user_data.email,
        password=user_data.password,
        name=user_data.name,
        role=user_data.role
    )
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already exists"
        )
    return existing_user