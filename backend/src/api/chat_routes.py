"""
Chat processing endpoint for natural language processing
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from ..models.task import Task
from ..models.user import User
from ..services.task_service import TaskService
from ..config.database import get_db
from ..services.auth_service import get_current_user
from ..services.kafka_service import kafka_service
import re
from datetime import datetime, timedelta


class ChatMessage(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    tasks_affected: List[Task] = []


router = APIRouter(prefix="/chat", tags=["chat"])


def parse_natural_language(message: str) -> dict:
    """
    Simple natural language parser to extract task information.
    In a real implementation, this would use NLP models or services.
    """
    # Convert to lowercase for easier processing
    lower_msg = message.lower()
    
    # Extract task title (everything after "add a task to" or "add task to" or similar)
    title_match = re.search(r'(?:add a task to |add task to |create a task to |create task to )(.+?)(?:\s|$)', lower_msg)
    if title_match:
        title = title_match.group(1).strip()
    else:
        # If no explicit command, use the entire message as the task
        title = message.strip()
    
    # Extract due date/time
    due_date = None
    
    # Look for time expressions
    time_match = re.search(r'(\d{1,2}:\d{2}\s*(?:am|pm)?|\bat\b\s*\d{1,2}(?::\d{2})?\s*(?:am|pm)?)', message, re.IGNORECASE)
    if time_match:
        time_str = time_match.group(1)
        # This is a simplified time parsing - in reality, you'd need more sophisticated NLP
        if 'tomorrow' in lower_msg:
            due_date = datetime.now() + timedelta(days=1)
        elif 'today' in lower_msg:
            due_date = datetime.now()
        else:
            due_date = datetime.now() + timedelta(hours=1)  # Default to 1 hour from now
    
    # Look for date expressions
    date_match = re.search(r'(?:on|by)\s+(\d{1,2}[/-]\d{1,2}|(?:january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{1,2})', message, re.IGNORECASE)
    if date_match:
        date_str = date_match.group(1)
        # This is a simplified date parsing - in reality, you'd need more sophisticated NLP
        if 'tomorrow' in lower_msg:
            due_date = datetime.now() + timedelta(days=1)
        elif 'next week' in lower_msg:
            due_date = datetime.now() + timedelta(weeks=1)
    
    # Look for recurring tasks
    recurrence_pattern = None
    if 'every day' in lower_msg or 'daily' in lower_msg:
        recurrence_pattern = 'daily'
    elif 'every week' in lower_msg or 'weekly' in lower_msg:
        recurrence_pattern = 'weekly'
    elif 'every month' in lower_msg or 'monthly' in lower_msg:
        recurrence_pattern = 'monthly'
    
    return {
        "title": title,
        "due_date": due_date,
        "recurrence_pattern": recurrence_pattern
    }


@router.post("/process", response_model=ChatResponse)
async def process_chat_message(
    chat_message: ChatMessage,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Process natural language input for task management."""
    # Parse the natural language message
    parsed_data = parse_natural_language(chat_message.message)
    
    # Create a task based on the parsed data
    task_service = TaskService(db, kafka_service)
    
    # Prepare the task creation data
    from ..models.task import TaskCreate
    task_create = TaskCreate(
        title=parsed_data["title"],
        due_date=parsed_data["due_date"],
        recurrence_pattern=parsed_data["recurrence_pattern"]
    )
    
    # Create the task
    created_task = task_service.create_task(task_create, user_id=current_user.id)
    
    # Generate a response
    response_text = f"I've added '{created_task.title}' to your tasks"
    if created_task.due_date:
        response_text += f" for {created_task.due_date.strftime('%Y-%m-%d %H:%M')}"
    if created_task.recurrence_pattern:
        response_text += f" with {created_task.recurrence_pattern} recurrence"
    response_text += "."
    
    return ChatResponse(
        response=response_text,
        tasks_affected=[created_task]
    )


@router.post("/parse")
async def parse_message(chat_message: ChatMessage):
    """Parse a message without creating a task - for testing the NLP."""
    parsed_data = parse_natural_language(chat_message.message)
    return parsed_data