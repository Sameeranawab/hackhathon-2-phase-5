"""
Authentication routes for register/login/logout
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from typing import Optional
from jose import jwt
import os
from ..models.user import UserCreate, UserLogin, Token
from ..services.auth_service import (
    authenticate_user, 
    create_access_token, 
    create_refresh_token,
    get_password_hash,
    generate_2fa_secret,
    verify_2fa_token
)
from ..config.database import get_db
from datetime import timedelta


router = APIRouter(prefix="/auth", tags=["authentication"])

# Initialize JWT settings
SECRET_KEY = os.getenv("JWT_SECRET", "your-default-secret-token-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


@router.post("/register", response_model=Token)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    # In a real implementation, you would check if the user already exists
    # and hash the password before storing it
    
    # Hash the password
    hashed_password = get_password_hash(user.password)
    
    # In a real implementation, you would create the user in the database
    # For now, we'll just return tokens
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(data={"sub": user.email})
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/login", response_model=Token)
async def login(user_credentials: UserLogin, db: Session = Depends(get_db)):
    """Authenticate user and return access token."""
    user = authenticate_user(db, user_credentials.email, user_credentials.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # In a real implementation, you would check if 2FA is enabled
    # and verify the 2FA token if required
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(data={"sub": user.email})
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/enable-2fa")
async def enable_2fa(
    db: Session = Depends(get_db),
    token: str = Depends(HTTPBearer())
):
    """Enable 2FA for the current user."""
    # Generate a 2FA secret for the user
    secret = generate_2fa_secret()
    
    # In a real implementation, you would store this secret in the database
    # associated with the user and return a QR code for the authenticator app
    
    return {
        "detail": "2FA setup initiated. Scan the QR code with your authenticator app.",
        "secret": secret  # This would normally be returned as a QR code
    }


@router.post("/verify-2fa")
async def verify_2fa(
    token: str,
    db: Session = Depends(get_db),
    current_token: str = Depends(HTTPBearer())
):
    """Verify the 2FA token provided by the user."""
    # In a real implementation, you would retrieve the user's 2FA secret
    # from the database and verify the provided token against it
    
    # For demonstration purposes, we'll just verify against a dummy secret
    dummy_secret = "JBSWY3DPEHPK3PXP"  # This is just for demo
    is_valid = verify_2fa_token(dummy_secret, token)
    
    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid 2FA token"
        )
    
    return {"detail": "2FA verified successfully"}