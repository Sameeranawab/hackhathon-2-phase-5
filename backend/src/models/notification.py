"""
Notification model representing alerts sent to users for reminders or task updates
"""
from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime


class NotificationBase(BaseModel):
    user_id: str  # UUID of the user receiving the notification
    task_id: str  # UUID of the associated task
    channel: str  # email, sms, push
    message: str = Field(..., min_length=1)  # The notification message
    scheduled_at: datetime  # When to send the notification
    status: str = "pending"  # pending, sent, failed

    @validator('channel')
    def validate_channel(cls, v):
        if v not in ['email', 'sms', 'push']:
            raise ValueError('channel must be one of: email, sms, push')
        return v

    @validator('status')
    def validate_status(cls, v):
        if v not in ['pending', 'sent', 'failed']:
            raise ValueError('status must be one of: pending, sent, failed')
        return v

    @validator('scheduled_at')
    def validate_scheduled_time(cls, v):
        if v < datetime.utcnow():
            raise ValueError('scheduled_at cannot be in the past')
        return v


class NotificationCreate(NotificationBase):
    pass


class NotificationUpdate(BaseModel):
    status: Optional[str] = None
    sent_at: Optional[datetime] = None


class Notification(NotificationBase):
    id: str
    created_at: datetime
    updated_at: datetime
    sent_at: Optional[datetime] = None

    class Config:
        from_attributes = True