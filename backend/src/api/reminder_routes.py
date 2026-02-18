"""
Reminder routes
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from ..models.user import User
from ..services.task_service import TaskService
from ..config.database import get_db
from ..services.auth_service import get_current_user
from ..services.kafka_service import kafka_service


router = APIRouter(prefix="/reminders", tags=["reminders"])


@router.get("/upcoming")
async def get_upcoming_reminders(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get upcoming reminders for the current user."""
    task_service = TaskService(db, kafka_service)
    tasks = task_service.get_tasks_for_reminder()
    return {"tasks": tasks}


@router.post("/schedule")
async def schedule_reminder(
    task_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Schedule a reminder for a specific task."""
    task_service = TaskService(db, kafka_service)
    
    # Get the task
    task = task_service.get_task_by_id(task_id, user_id=current_user.id)
    if not task:
        return {"error": "Task not found"}
    
    # Schedule the reminder
    success = task_service.schedule_reminder(task)
    
    if success:
        return {"message": f"Reminder scheduled for task '{task.title}'"}
    else:
        return {"error": "Failed to schedule reminder"}