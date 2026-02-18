"""
Guest model representing an unauthenticated visitor with temporary session-bound tasks
"""
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime, timedelta


class GuestBase(BaseModel):
    session_id: str = Field(..., min_length=1)  # Links to browser session
    
    @validator('session_id')
    def validate_session_id(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Session ID cannot be empty')
        return v


class GuestCreate(GuestBase):
    pass


class Guest(GuestBase):
    id: str
    created_at: datetime
    expires_at: datetime  # Typically 24 hours from creation

    class Config:
        from_attributes = True