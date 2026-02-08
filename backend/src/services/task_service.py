from sqlmodel import Session, select
from typing import List, Optional
from fastapi import HTTPException, status
from uuid import UUID
from datetime import datetime
from ..models.task import Task, TaskCreate, TaskUpdate, TaskStatus
from ..models.user import User


class TaskService:
    """
    Service class for handling task-related operations.
    """
    
    @staticmethod
    def create_task(session: Session, task_create: TaskCreate, user_id: UUID) -> Task:
        """
        Create a new task for a user.
        
        Args:
            session: Database session
            task_create: Task creation data
            user_id: ID of the user creating the task
            
        Returns:
            Task: The newly created task
        """
        db_task = Task.from_orm(task_create)
        db_task.user_id = user_id
        
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        
        return db_task
    
    @staticmethod
    def get_tasks_for_user(
        session: Session, 
        user_id: UUID, 
        status_filter: Optional[TaskStatus] = None,
        limit: int = 20,
        offset: int = 0
    ) -> List[Task]:
        """
        Get tasks for a specific user with optional filters.
        
        Args:
            session: Database session
            user_id: ID of the user whose tasks to retrieve
            status_filter: Optional status to filter tasks by
            limit: Maximum number of tasks to return
            offset: Number of tasks to skip
            
        Returns:
            List[Task]: List of tasks for the user
        """
        statement = select(Task).where(Task.user_id == user_id)
        
        if status_filter:
            statement = statement.where(Task.status == status_filter)
            
        statement = statement.offset(offset).limit(limit)
        
        tasks = session.exec(statement).all()
        return tasks
    
    @staticmethod
    def get_task_by_id_and_user(session: Session, task_id: UUID, user_id: UUID) -> Optional[Task]:
        """
        Get a specific task by its ID and user ID.
        
        Args:
            session: Database session
            task_id: ID of the task to retrieve
            user_id: ID of the user who owns the task
            
        Returns:
            Task: The task if found and owned by the user, None otherwise
        """
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.exec(statement).first()
        return task
    
    @staticmethod
    def update_task(
        session: Session, 
        task_id: UUID, 
        task_update: TaskUpdate, 
        user: User
    ) -> Optional[Task]:
        """
        Update a task if the user owns it.
        
        Args:
            session: Database session
            task_id: ID of the task to update
            task_update: Task update data
            user: User requesting the update
            
        Returns:
            Task: Updated task if successful, None if not found or not owned by user
            
        Raises:
            HTTPException: If trying to update a completed task
        """
        db_task = TaskService.get_task_by_id_and_user(session, task_id, user.id)
        
        if not db_task:
            return None
        
        # Check if trying to update a completed task (except to reopen)
        if (db_task.status == TaskStatus.COMPLETED and 
            task_update.status != TaskStatus.PENDING and 
            task_update.status is not None):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot modify a completed task except to reopen it"
            )
        
        # Update task fields
        update_data = task_update.dict(exclude_unset=True)
        
        # Handle status change to completed
        if update_data.get('status') == TaskStatus.COMPLETED:
            update_data['completed_at'] = datetime.utcnow()
        elif ('status' in update_data and 
              update_data['status'] != TaskStatus.COMPLETED and 
              db_task.status == TaskStatus.COMPLETED):
            # Clear completed_at when reopening
            update_data['completed_at'] = None
        
        for field, value in update_data.items():
            setattr(db_task, field, value)
        
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        
        return db_task
    
    @staticmethod
    def delete_task(session: Session, task_id: UUID, user: User) -> bool:
        """
        Delete a task if the user owns it.
        
        Args:
            session: Database session
            task_id: ID of the task to delete
            user: User requesting the deletion
            
        Returns:
            bool: True if task was deleted, False if not found or not owned by user
        """
        db_task = TaskService.get_task_by_id_and_user(session, task_id, user.id)
        
        if not db_task:
            return False
        
        session.delete(db_task)
        session.commit()
        
        return True
    
    @staticmethod
    def toggle_task_completion(session: Session, task_id: UUID, user: User, completed: bool) -> Optional[Task]:
        """
        Toggle the completion status of a task.
        
        Args:
            session: Database session
            task_id: ID of the task to update
            user: User requesting the update
            completed: Whether the task should be marked as completed
            
        Returns:
            Task: Updated task if successful, None if not found or not owned by user
        """
        db_task = TaskService.get_task_by_id_and_user(session, task_id, user.id)
        
        if not db_task:
            return None
        
        # Update status based on completed flag
        if completed:
            db_task.status = TaskStatus.COMPLETED
            db_task.completed_at = datetime.utcnow()
        else:
            db_task.status = TaskStatus.PENDING
            db_task.completed_at = None
        
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        
        return db_task