from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
import os

# Use a PBKDF2 scheme to avoid relying on the system `bcrypt` C extension
pwd = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")
secret = os.getenv("SECRET_KEY")

def hash_password(p):
    return pwd.hash(p)

def verify_password(p, h):
    return pwd.verify(p, h)

def create_token(data: dict):
    if not secret:
        raise RuntimeError("SECRET_KEY environment variable is not set")
    data = data.copy()
    data["exp"] = datetime.utcnow() + timedelta(minutes=60)
    return jwt.encode(data, secret, algorithm="HS256")