"""
Task routes with proper authentication checks
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.task import Task, TaskCreate, TaskUpdate
from ..models.user import User
from ..services.task_service import TaskService
from ..config.database import get_db
from ..services.auth_service import get_current_user
from ..services.kafka_service import kafka_service


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=List[Task])
async def get_tasks(
    status: Optional[str] = Query(None, description="Filter tasks by status"),
    limit: int = Query(20, ge=1, le=100, description="Number of tasks to return"),
    offset: int = Query(0, ge=0, description="Offset for pagination"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get tasks for the current user with optional filtering."""
    task_service = TaskService(db, kafka_service)
    tasks = task_service.get_tasks(user_id=current_user.id, status=status, limit=limit, offset=offset)
    return tasks


@router.post("/", response_model=Task)
async def create_task(
    task_create: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new task for the current user."""
    task_service = TaskService(db, kafka_service)
    task = task_service.create_task(task_create, user_id=current_user.id)
    return task


@router.get("/{task_id}", response_model=Task)
async def get_task(
    task_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific task by ID."""
    task_service = TaskService(db, kafka_service)
    task = task_service.get_task_by_id(task_id, user_id=current_user.id)
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task


@router.put("/{task_id}", response_model=Task)
async def update_task(
    task_id: str,
    task_update: TaskUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a task."""
    task_service = TaskService(db, kafka_service)
    task = task_service.update_task(task_id, task_update, user_id=current_user.id)
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task


@router.delete("/{task_id}")
async def delete_task(
    task_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a task."""
    task_service = TaskService(db, kafka_service)
    success = task_service.delete_task(task_id, user_id=current_user.id)
    
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return {"detail": "Task deleted successfully"}


@router.patch("/{task_id}/complete", response_model=Task)
async def complete_task(
    task_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Mark a task as completed."""
    task_service = TaskService(db, kafka_service)
    task = task_service.complete_task(task_id, user_id=current_user.id)
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task