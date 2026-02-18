"""
Task service with CRUD operations
"""
from typing import List, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..models.task import Task, TaskCreate, TaskUpdate
from ..models.user import User
from ..models.guest import Guest
from .kafka_service import KafkaService
import uuid


class TaskService:
    def __init__(self, db: Session, kafka_service: KafkaService):
        self.db = db
        self.kafka_service = kafka_service

    def create_task(self, task_create: TaskCreate, user_id: Optional[str] = None) -> Task:
        """Create a new task."""
        # In a real implementation, this would create a task in the database
        # For now, returning a dummy task
        task = Task(
            id=str(uuid.uuid4()),
            title=task_create.title,
            description=task_create.description,
            status=task_create.status,
            due_date=task_create.due_date,
            recurrence_pattern=task_create.recurrence_pattern,
            user_id=user_id,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        # Publish task.created event to Kafka
        self.kafka_service.publish_event("task.created", {
            "task_id": task.id,
            "user_id": user_id,
            "title": task.title
        })
        
        return task

    def get_tasks(self, user_id: Optional[str] = None, status: Optional[str] = None, 
                  limit: int = 20, offset: int = 0) -> List[Task]:
        """Get tasks for a user with optional filters."""
        # In a real implementation, this would query the database
        # For now, returning dummy tasks
        tasks = []
        for i in range(limit):
            task = Task(
                id=str(uuid.uuid4()),
                title=f"Sample task {i}",
                description="This is a sample task",
                status="pending",
                due_date=None,
                recurrence_pattern=None,
                user_id=user_id,
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            tasks.append(task)
        return tasks

    def get_task_by_id(self, task_id: str, user_id: Optional[str] = None) -> Optional[Task]:
        """Get a specific task by ID."""
        # In a real implementation, this would query the database
        # For now, returning a dummy task if ID matches pattern
        if task_id.startswith("valid"):
            return Task(
                id=task_id,
                title="Sample task",
                description="This is a sample task",
                status="pending",
                due_date=None,
                recurrence_pattern=None,
                user_id=user_id,
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
        return None

    def update_task(self, task_id: str, task_update: TaskUpdate, user_id: Optional[str] = None) -> Optional[Task]:
        """Update a task."""
        # In a real implementation, this would update the task in the database
        # For now, returning a dummy updated task
        if task_id.startswith("valid"):
            task = Task(
                id=task_id,
                title=task_update.title or f"Updated task {task_id}",
                description=task_update.description or "Updated description",
                status=task_update.status or "pending",
                due_date=task_update.due_date,
                recurrence_pattern=task_update.recurrence_pattern,
                user_id=user_id,
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            
            # Publish task.updated event to Kafka
            self.kafka_service.publish_event("task.updated", {
                "task_id": task.id,
                "user_id": user_id,
                "status": task.status
            })
            
            return task
        return None

    def delete_task(self, task_id: str, user_id: Optional[str] = None) -> bool:
        """Delete a task."""
        # In a real implementation, this would delete the task from the database
        # For now, returning True if ID matches pattern
        if task_id.startswith("valid"):
            # Publish task.deleted event to Kafka (we'll treat this as a completed task for the demo)
            self.kafka_service.publish_event("task.completed", {
                "task_id": task_id,
                "user_id": user_id
            })
            return True
        return False

    def complete_task(self, task_id: str, user_id: Optional[str] = None) -> Optional[Task]:
        """Mark a task as completed."""
        # In a real implementation, this would update the task in the database
        # For now, returning a dummy completed task
        if task_id.startswith("valid"):
            task = Task(
                id=task_id,
                title="Sample task",
                description="This is a sample task",
                status="completed",
                due_date=None,
                recurrence_pattern=None,
                user_id=user_id,
                created_at=datetime.now(),
                updated_at=datetime.now(),
                completed_at=datetime.now()
            )
            
            # Publish task.completed event to Kafka
            self.kafka_service.publish_event("task.completed", {
                "task_id": task.id,
                "user_id": user_id
            })
            
            return task
        return None

    def get_tasks_for_reminder(self) -> List[Task]:
        """Get tasks that need reminders (due within the next hour)."""
        # In a real implementation, this would query the database for tasks
        # with due dates within the next hour
        # For now, returning dummy tasks
        tasks = []
        for i in range(3):
            task = Task(
                id=str(uuid.uuid4()),
                title=f"Task for reminder {i}",
                description="This task needs a reminder",
                status="pending",
                due_date=datetime.now() + timedelta(minutes=30),
                recurrence_pattern=None,
                user_id=str(uuid.uuid4()),
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            tasks.append(task)
        return tasks

    def schedule_reminder(self, task: Task) -> bool:
        """Schedule a reminder for a task."""
        # In a real implementation, this would schedule a reminder in the database
        # For now, publishing a reminder event to Kafka
        self.kafka_service.publish_event("task.reminder", {
            "task_id": task.id,
            "user_id": task.user_id,
            "due_date": task.due_date.isoformat() if task.due_date else None
        })
        return True