from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
import uuid
from enum import Enum


class TaskStatus(str, Enum):
    """
    Enum for task status values.
    """
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class TaskPriority(str, Enum):
    """
    Enum for task priority values.
    """
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TaskBase(SQLModel):
    """
    Base model for Task with shared attributes.
    """
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: TaskStatus = Field(default=TaskStatus.PENDING)
    priority: TaskPriority = Field(default=TaskPriority.MEDIUM)
    due_date: Optional[datetime] = Field(default=None)


class Task(TaskBase, table=True):
    """
    Task model representing a todo item with content text, completion status, 
    and metadata (timestamps, owner).
    
    Attributes:
        id: Unique identifier for the task (UUID)
        user_id: References the user who owns this task (Foreign Key)
        title: Brief title or summary of the task
        description: Detailed description of the task (optional)
        status: Current status of the task (pending, in_progress, completed)
        priority: Priority level of the task (low, medium, high, urgent)
        due_date: Deadline for completing the task (optional)
        completed_at: Timestamp when the task was marked as completed (optional)
        created_at: Timestamp when the task was created
        updated_at: Timestamp when the task was last updated
    """
    __tablename__ = "tasks"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="users.id", nullable=False)
    completed_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class TaskCreate(TaskBase):
    """
    Model for creating a new task.
    """
    pass


class TaskUpdate(SQLModel):
    """
    Model for updating task information.
    
    Attributes:
        title: Brief title or summary of the task (optional)
        description: Detailed description of the task (optional)
        status: Current status of the task (optional)
        priority: Priority level of the task (optional)
        due_date: Deadline for completing the task (optional)
    """
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    due_date: Optional[datetime] = None


class TaskRead(TaskBase):
    """
    Model for reading task information.
    
    Attributes:
        id: Unique identifier for the task
        user_id: References the user who owns this task
        completed_at: Timestamp when the task was marked as completed (optional)
        created_at: Timestamp when the task was created
        updated_at: Timestamp when the task was last updated
    """
    id: uuid.UUID
    user_id: uuid.UUID
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime