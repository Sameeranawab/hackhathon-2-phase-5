"""
Task model representing a user's to-do item
"""
from sqlalchemy import Column, Integer, String, DateTime, UUID, Boolean, Text
from sqlalchemy.dialects.postgresql import UUID as PostgresUUID
from sqlalchemy.sql import func
import uuid
from datetime import datetime
from pydantic import BaseModel, Field, validator
from typing import Optional, List


class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: str = "pending"  # pending, in-progress, completed, cancelled
    due_date: Optional[datetime] = None
    recurrence_pattern: Optional[str] = None  # daily, weekly, monthly
    user_id: Optional[str] = None  # UUID for authenticated users, None for guest tasks

    @validator('status')
    def validate_status(cls, v):
        if v not in ['pending', 'in-progress', 'completed', 'cancelled']:
            raise ValueError('status must be one of: pending, in-progress, completed, cancelled')
        return v

    @validator('recurrence_pattern')
    def validate_recurrence_pattern(cls, v):
        if v and v not in ['daily', 'weekly', 'monthly']:
            raise ValueError('recurrence_pattern must be one of: daily, weekly, monthly')
        return v

    @validator('due_date')
    def validate_due_date(cls, v):
        if v and v < datetime.utcnow():
            raise ValueError('due_date cannot be in the past')
        return v


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    status: Optional[str] = None
    due_date: Optional[datetime] = None
    recurrence_pattern: Optional[str] = None


class Task(TaskBase):
    id: str
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True