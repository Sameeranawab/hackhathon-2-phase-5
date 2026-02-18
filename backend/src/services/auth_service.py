"""
Authentication service with 2FA support
"""
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
import os
from ..models.user import User, UserCreate, UserLogin
from sqlalchemy.orm import Session
import secrets
import pyotp
from datetime import timezone


# Initialize password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Initialize JWT settings
SECRET_KEY = os.getenv("JWT_SECRET", "your-default-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

# Initialize HTTP Bearer scheme
security = HTTPBearer()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password."""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash a plain password."""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def create_refresh_token(data: dict):
    """Create a JWT refresh token."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire, "type": "refresh"})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def verify_token(token: str) -> Optional[dict]:
    """Verify a JWT token and return the payload if valid."""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None


def get_current_user(token: str = Depends(security)) -> Optional[User]:
    """Get the current user from the token."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    token_data = verify_token(token.credentials)
    if token_data is None:
        raise credentials_exception
    
    email: str = token_data.get("sub")
    if email is None:
        raise credentials_exception
    
    # In a real implementation, you would fetch the user from the database
    # For now, returning a dummy user
    return User(
        id="dummy-id",
        email=email,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )


def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
    """
    Authenticate a user by email and password.
    In a real implementation, this would query the database.
    """
    # This is a placeholder implementation
    # In a real app, you would query the database for the user
    # and verify the password
    if email == "admin@example.com" and password == "valid-password":
        return User(
            id="1",
            email=email,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
    return None


def generate_2fa_secret() -> str:
    """Generate a secret for 2FA."""
    return pyotp.random_base32()


def verify_2fa_token(secret: str, token: str) -> bool:
    """Verify a 2FA token against the secret."""
    totp = pyotp.TOTP(secret)
    return totp.verify(token)


def generate_recovery_codes() -> list:
    """Generate recovery codes for 2FA."""
    return [secrets.token_urlsafe(16) for _ in range(10)]