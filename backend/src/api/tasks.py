from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session
from typing import List
from uuid import UUID
from ..database.database import get_engine
from ..models.task import Task, TaskCreate, TaskUpdate, TaskRead, TaskStatus
from ..models.user import UserRead
from ..services.task_service import TaskService
from ..utils.auth import get_current_user_from_token


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=List[TaskRead])
def get_tasks(
    current_user: UserRead = Depends(get_current_user_from_token),
    status_filter: TaskStatus = Query(None, description="Filter tasks by status"),
    limit: int = Query(20, ge=1, le=100, description="Maximum number of tasks to return"),
    offset: int = Query(0, ge=0, description="Number of tasks to skip")
):
    """
    Get user's tasks with optional filters.
    
    Args:
        current_user: The authenticated user (extracted from token)
        status_filter: Optional status to filter tasks by
        limit: Maximum number of tasks to return
        offset: Number of tasks to skip
        
    Returns:
        List[TaskRead]: List of tasks for the current user
    """
    engine = get_engine()
    with Session(engine) as session:
        tasks = TaskService.get_tasks_for_user(
            session, current_user.id, status_filter, limit, offset
        )
        return tasks


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    task_create: TaskCreate,
    current_user: UserRead = Depends(get_current_user_from_token)
):
    """
    Create a new task for the authenticated user.
    
    Args:
        task_create: Task creation data
        current_user: The authenticated user (extracted from token)
        
    Returns:
        TaskRead: The created task
    """
    engine = get_engine()
    with Session(engine) as session:
        return TaskService.create_task(session, task_create, current_user.id)


@router.get("/{task_id}", response_model=TaskRead)
def get_task(
    task_id: UUID,
    current_user: UserRead = Depends(get_current_user_from_token)
):
    """
    Get a specific task by ID.
    
    Args:
        task_id: ID of the task to retrieve
        current_user: The authenticated user (extracted from token)
        
    Returns:
        TaskRead: The requested task
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    engine = get_engine()
    with Session(engine) as session:
        task = TaskService.get_task_by_id_and_user(session, task_id, current_user.id)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        return task


@router.put("/{task_id}", response_model=TaskRead)
def update_task(
    task_id: UUID,
    task_update: TaskUpdate,
    current_user: UserRead = Depends(get_current_user_from_token)
):
    """
    Update an existing task for the authenticated user.
    
    Args:
        task_id: ID of the task to update
        task_update: Task update data
        current_user: The authenticated user (extracted from token)
        
    Returns:
        TaskRead: The updated task
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    engine = get_engine()
    with Session(engine) as session:
        updated_task = TaskService.update_task(session, task_id, task_update, current_user)
        if not updated_task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        return updated_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: UUID,
    current_user: UserRead = Depends(get_current_user_from_token)
):
    """
    Delete a task for the authenticated user.
    
    Args:
        task_id: ID of the task to delete
        current_user: The authenticated user (extracted from token)
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    engine = get_engine()
    with Session(engine) as session:
        deleted = TaskService.delete_task(session, task_id, current_user)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )


@router.patch("/{task_id}/complete", response_model=TaskRead)
def toggle_task_complete(
    task_id: UUID,
    completed: bool = Query(..., description="Whether the task is completed"),
    current_user: UserRead = Depends(get_current_user_from_token)
):
    """
    Toggle the completion status of a task.
    
    Args:
        task_id: ID of the task to update
        completed: Whether the task should be marked as completed
        current_user: The authenticated user (extracted from token)
        
    Returns:
        TaskRead: The updated task
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    engine = get_engine()
    with Session(engine) as session:
        updated_task = TaskService.toggle_task_completion(session, task_id, current_user, completed)
        if not updated_task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        return updated_task