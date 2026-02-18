"""
Reminder scheduler service
"""
from datetime import datetime, timedelta
from typing import List
from ..services.task_service import TaskService
from ..services.notification_service import NotificationService
from ..models.task import Task
from ..models.notification import NotificationCreate
from ..services.kafka_service import KafkaService
import asyncio
import threading


class ReminderSchedulerService:
    def __init__(self, task_service: TaskService, notification_service: NotificationService, kafka_service: KafkaService):
        self.task_service = task_service
        self.notification_service = notification_service
        self.kafka_service = kafka_service
        self.running = False

    async def start_scheduler(self):
        """Start the reminder scheduler."""
        self.running = True
        print("Reminder scheduler started")
        
        while self.running:
            # Check for tasks that need reminders
            tasks_for_reminder = self.task_service.get_tasks_for_reminder()
            
            for task in tasks_for_reminder:
                # Create a notification for the task
                notification_data = NotificationCreate(
                    user_id=task.user_id,
                    task_id=task.id,
                    channel="email",  # Default to email, could be configurable
                    message=f"Reminder: Your task '{task.title}' is due soon!",
                    scheduled_at=task.due_date
                )
                
                # Create and schedule the notification
                notification = self.notification_service.create_notification(notification_data)
                self.notification_service.schedule_notification(notification)
                
                # Send the notification immediately for demo purposes
                self.notification_service.send_notification(notification)
            
            # Wait for 60 seconds before checking again
            await asyncio.sleep(60)

    def stop_scheduler(self):
        """Stop the reminder scheduler."""
        self.running = False
        print("Reminder scheduler stopped")

    def schedule_recurring_task(self, task: Task) -> bool:
        """Schedule a recurring task to be recreated when the recurrence interval elapses."""
        # In a real implementation, this would schedule a job to recreate the task
        # based on its recurrence pattern
        if task.recurrence_pattern:
            self.kafka_service.publish_event("task.recurring", {
                "task_id": task.id,
                "user_id": task.user_id,
                "recurrence_pattern": task.recurrence_pattern,
                "original_due_date": task.due_date.isoformat() if task.due_date else None
            })
            return True
        return False