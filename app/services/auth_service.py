from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import verify_password, create_token, hash_password

def authenticate(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if not user or not verify_password(password, user.password):
        return None
    return create_token({"sub": user.username, "role": user.role})

def register(db: Session, username: str, email: str, password: str, name: str, role: str = "USER"):
    # Check if user already exists
    existing_user = db.query(User).filter(
        (User.username == username) | (User.email == email)
    ).first()
    if existing_user:
        return None
    
    # Create new user with hashed password
    new_user = User(
        username=username,
        email=email,
        password=hash_password(password),
        name=name,
        role=role,
        is_active=True
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user