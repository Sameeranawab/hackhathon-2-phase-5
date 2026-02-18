"""
Notification service with multi-channel support
"""
from typing import List, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from ..models.notification import Notification, NotificationCreate, NotificationUpdate
from ..models.user import User
from ..services.kafka_service import KafkaService
import uuid
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import requests
import asyncio


class NotificationService:
    def __init__(self, db: Session, kafka_service: KafkaService):
        self.db = db
        self.kafka_service = kafka_service

    def create_notification(self, notification_create: NotificationCreate) -> Notification:
        """Create a new notification."""
        # In a real implementation, this would create a notification in the database
        # For now, returning a dummy notification
        notification = Notification(
            id=str(uuid.uuid4()),
            user_id=notification_create.user_id,
            task_id=notification_create.task_id,
            channel=notification_create.channel,
            message=notification_create.message,
            scheduled_at=notification_create.scheduled_at,
            status=notification_create.status,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        return notification

    def get_notifications(self, user_id: str, status: Optional[str] = None) -> List[Notification]:
        """Get notifications for a user with optional status filter."""
        # In a real implementation, this would query the database
        # For now, returning dummy notifications
        notifications = []
        for i in range(3):
            notification = Notification(
                id=str(uuid.uuid4()),
                user_id=user_id,
                task_id=str(uuid.uuid4()),
                channel="email",
                message=f"Sample notification {i}",
                scheduled_at=datetime.now() + timedelta(minutes=5),
                status="pending",
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            notifications.append(notification)
        return notifications

    def send_notification(self, notification: Notification) -> bool:
        """Send a notification via the specified channel."""
        try:
            if notification.channel == "email":
                self._send_email(notification)
            elif notification.channel == "sms":
                self._send_sms(notification)
            elif notification.channel == "push":
                self._send_push(notification)
            
            # Update notification status to 'sent'
            notification.status = "sent"
            notification.sent_at = datetime.now()
            
            return True
        except Exception as e:
            print(f"Failed to send notification: {str(e)}")
            # Update notification status to 'failed'
            notification.status = "failed"
            return False

    def _send_email(self, notification: Notification):
        """Send an email notification."""
        # In a real implementation, this would use an email service
        # For now, we'll just print the email details
        print(f"Sending email to user {notification.user_id}: {notification.message}")

    def _send_sms(self, notification: Notification):
        """Send an SMS notification."""
        # In a real implementation, this would use an SMS service like Twilio
        # For now, we'll just print the SMS details
        print(f"Sending SMS to user {notification.user_id}: {notification.message}")

    def _send_push(self, notification: Notification):
        """Send a push notification."""
        # In a real implementation, this would use a push notification service
        # For now, we'll just print the push details
        print(f"Sending push notification to user {notification.user_id}: {notification.message}")

    def schedule_notification(self, notification: Notification) -> bool:
        """Schedule a notification to be sent at a later time."""
        # In a real implementation, this would schedule the notification in a job queue
        # For now, we'll just publish an event to Kafka
        self.kafka_service.publish_event("notification.scheduled", {
            "notification_id": notification.id,
            "user_id": notification.user_id,
            "task_id": notification.task_id,
            "channel": notification.channel,
            "scheduled_at": notification.scheduled_at.isoformat()
        })
        return True

    def get_pending_notifications(self) -> List[Notification]:
        """Get all pending notifications that should be sent now."""
        # In a real implementation, this would query the database for notifications
        # where status is 'pending' and scheduled_at is in the past
        # For now, returning dummy notifications
        notifications = []
        for i in range(2):
            notification = Notification(
                id=str(uuid.uuid4()),
                user_id=str(uuid.uuid4()),
                task_id=str(uuid.uuid4()),
                channel="email",
                message=f"Pending notification {i}",
                scheduled_at=datetime.now() - timedelta(minutes=5),
                status="pending",
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            notifications.append(notification)
        return notifications