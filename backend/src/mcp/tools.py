import os
from typing import Dict, Any
from ..services.task_service import TaskService
from ..services.conversation_service import ConversationService
from ..database.database import get_session
from sqlmodel import Session
from uuid import UUID
from ..models.user import User
from ..models.task import Task


class MCPTaskTools:
    """
    MCP tools for task operations that the AI agent can call.
    """
    
    def __init__(self):
        # We'll initialize services when needed
        pass
    
    async def _get_services(self, user_id: UUID) -> tuple[TaskService, ConversationService, Session]:
        """Helper to get service instances with session."""
        session = next(get_session())
        task_service = TaskService(session)
        conversation_service = ConversationService(session)
        return task_service, conversation_service, session
    
    async def add_task(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add a new task for the user.
        Expected args: {'user_id': UUID, 'title': str, 'description': str (optional)}
        """
        user_id = UUID(args['user_id'])
        title = args['title']
        description = args.get('description', '')
        
        task_service, _, session = await self._get_services(user_id)
        
        try:
            # Create a new task
            from ..models.task import TaskCreate
            task_create = TaskCreate(title=title, description=description, user_id=user_id)
            new_task = task_service.create_task(task_create)
            
            # Commit and close session
            session.commit()
            session.close()
            
            return {
                "success": True,
                "task_id": str(new_task.id),
                "message": f"Task '{title}' has been added successfully."
            }
        except Exception as e:
            session.rollback()
            session.close()
            return {
                "success": False,
                "error": str(e)
            }
    
    async def list_tasks(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """
        List tasks for the user.
        Expected args: {'user_id': UUID}
        """
        user_id = UUID(args['user_id'])
        
        task_service, _, session = await self._get_services(user_id)
        
        try:
            tasks = task_service.get_user_tasks(user_id)
            
            # Convert tasks to serializable format
            tasks_data = [
                {
                    "id": str(task.id),
                    "title": task.title,
                    "description": task.description,
                    "completed": task.completed,
                    "created_at": task.created_at.isoformat() if task.created_at else None
                }
                for task in tasks
            ]
            
            # Close session
            session.close()
            
            return {
                "success": True,
                "tasks": tasks_data
            }
        except Exception as e:
            session.close()
            return {
                "success": False,
                "error": str(e)
            }
    
    async def complete_task(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """
        Mark a task as completed.
        Expected args: {'user_id': UUID, 'task_id': UUID}
        """
        user_id = UUID(args['user_id'])
        task_id = UUID(args['task_id'])
        
        task_service, _, session = await self._get_services(user_id)
        
        try:
            # Verify that the task belongs to the user
            task = task_service.get_task_by_id(task_id)
            if not task or task.user_id != user_id:
                return {
                    "success": False,
                    "error": "Task not found or does not belong to user"
                }
            
            # Update task completion status
            from ..models.task import TaskUpdate
            task_update = TaskUpdate(completed=True)
            updated_task = task_service.update_task(task_id, task_update)
            
            # Commit and close session
            session.commit()
            session.close()
            
            return {
                "success": True,
                "message": f"Task '{updated_task.title}' has been marked as completed."
            }
        except Exception as e:
            session.rollback()
            session.close()
            return {
                "success": False,
                "error": str(e)
            }
    
    async def delete_task(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """
        Delete a task.
        Expected args: {'user_id': UUID, 'task_id': UUID}
        """
        user_id = UUID(args['user_id'])
        task_id = UUID(args['task_id'])
        
        task_service, _, session = await self._get_services(user_id)
        
        try:
            # Verify that the task belongs to the user
            task = task_service.get_task_by_id(task_id)
            if not task or task.user_id != user_id:
                return {
                    "success": False,
                    "error": "Task not found or does not belong to user"
                }
            
            # Delete the task
            success = task_service.delete_task(task_id)
            
            # Commit and close session
            session.commit()
            session.close()
            
            if success:
                return {
                    "success": True,
                    "message": "Task has been deleted successfully."
                }
            else:
                return {
                    "success": False,
                    "error": "Failed to delete task"
                }
        except Exception as e:
            session.rollback()
            session.close()
            return {
                "success": False,
                "error": str(e)
            }
    
    async def update_task(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update a task's title or description.
        Expected args: {'user_id': UUID, 'task_id': UUID, 'title': str (optional), 'description': str (optional)}
        """
        user_id = UUID(args['user_id'])
        task_id = UUID(args['task_id'])
        title = args.get('title')
        description = args.get('description')
        
        task_service, _, session = await self._get_services(user_id)
        
        try:
            # Verify that the task belongs to the user
            task = task_service.get_task_by_id(task_id)
            if not task or task.user_id != user_id:
                return {
                    "success": False,
                    "error": "Task not found or does not belong to user"
                }
            
            # Update the task
            from ..models.task import TaskUpdate
            task_update = TaskUpdate(title=title, description=description)
            updated_task = task_service.update_task(task_id, task_update)
            
            # Commit and close session
            session.commit()
            session.close()
            
            return {
                "success": True,
                "message": f"Task has been updated successfully.",
                "task": {
                    "id": str(updated_task.id),
                    "title": updated_task.title,
                    "description": updated_task.description,
                    "completed": updated_task.completed
                }
            }
        except Exception as e:
            session.rollback()
            session.close()
            return {
                "success": False,
                "error": str(e)
            }


# Create an instance of the tools
mcp_task_tools = MCPTaskTools()