import openai
from typing import Dict, Any, List
from ..config.settings import settings
from uuid import UUID


class TodoAgent:
    """
    AI agent that interprets natural language and calls MCP tools to manage tasks.
    """
    
    def __init__(self):
        # Initialize OpenAI client
        self.client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = "gpt-3.5-turbo"  # Could be configurable
        
    def process_message(self, user_message: str, user_id: UUID, conversation_history: List[Dict[str, str]] = None) -> str:
        """
        Process a user message and return the agent's response.
        
        Args:
            user_message: The message from the user
            user_id: The ID of the authenticated user
            conversation_history: Previous messages in the conversation for context
        
        Returns:
            The agent's response to the user
        """
        # Get recent tasks for context resolution
        recent_tasks = self._get_recent_tasks(user_id, conversation_history)
        
        # Construct the system message with instructions for the agent
        system_message = {
            "role": "system",
            "content": (
                "You are a helpful assistant for managing tasks. "
                "Interpret the user's natural language request and respond appropriately. "
                "If the user refers to tasks using pronouns like 'it', 'that', 'the first one', etc., "
                "map these references to specific tasks based on the conversation history. "
                "Recent tasks for this user: " + ", ".join([f"'{task['title']}' (ID: {task['id']})" for task in recent_tasks]) + " "
                "If the user wants to perform a task operation (add, list, complete, delete, update), "
                "respond with a structured command that can be parsed by the system. "
                "For example: '[COMMAND:ADD_TASK] Title: Buy groceries; Description: Get milk and bread' "
                "Or: '[COMMAND:LIST_TASKS]' "
                "Or: '[COMMAND:COMPLETE_TASK] ID: 12345678-1234-5678-9abc-123456789abc' "
                "For context-aware commands: '[COMMAND:COMPLETE_TASK] ID: {specific_task_id_from_context}' "
                "Keep responses friendly and helpful."
            )
        }
        
        # Prepare the conversation history for the AI
        messages = [system_message]
        
        if conversation_history:
            for msg in conversation_history:
                role = "user" if msg["role"] == "user" else "assistant"
                messages.append({
                    "role": role,
                    "content": msg["content"]
                })
        
        # Add the current user message
        messages.append({
            "role": "user",
            "content": user_message
        })
        
        try:
            # Call the OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            # Extract the response content
            ai_response = response.choices[0].message.content
            
            # Check if the response contains a command
            if "[COMMAND:" in ai_response and "]" in ai_response:
                # Extract the command part
                cmd_start = ai_response.find("[COMMAND:")
                cmd_end = ai_response.find("]", cmd_start)
                
                if cmd_start != -1 and cmd_end != -1:
                    command_part = ai_response[cmd_start:cmd_end + 1]
                    
                    # Process the command
                    result = self._execute_command(command_part, user_id)
                    
                    # Return the result of the command execution
                    return result.get("message", "Operation completed.")
            
            # If no command was found, return the AI's natural response
            return ai_response
            
        except Exception as e:
            return f"Sorry, I encountered an error processing your request: {str(e)}"
    
    def _get_recent_tasks(self, user_id: UUID, conversation_history: List[Dict[str, str]] = None) -> List[Dict[str, str]]:
        """
        Get recent tasks for context resolution.
        
        Args:
            user_id: The ID of the authenticated user
            conversation_history: Previous messages in the conversation for context
        
        Returns:
            List of recent tasks with IDs and titles
        """
        # Import here to avoid circular imports
        from ..services.task_service import TaskService
        from ..database.database import get_session
        from ..models.task import Task
        
        # Get a session and task service
        session = next(get_session())
        task_service = TaskService(session)
        
        try:
            # Get the user's tasks
            tasks = task_service.get_user_tasks(user_id)
            
            # Convert to a list of dictionaries with id and title
            recent_tasks = [
                {
                    "id": str(task.id),
                    "title": task.title,
                    "description": task.description,
                    "completed": task.completed
                }
                for task in tasks[-5:]  # Get the 5 most recent tasks
            ]
            
            return recent_tasks
        except Exception:
            # If there's an error, return an empty list
            return []
        finally:
            session.close()
    
    def _execute_command(self, command_str: str, user_id: UUID) -> Dict[str, Any]:
        """
        Execute a command extracted from the AI's response.
        
        Args:
            command_str: The command string extracted from AI response
            user_id: The ID of the authenticated user
        
        Returns:
            Result of the command execution
        """
        # Import here to avoid circular imports
        from .mcp.tools import mcp_task_tools
        
        # Parse the command
        if "[COMMAND:ADD_TASK]" in command_str:
            # Extract title and description
            title_start = command_str.find("Title:") + len("Title:")
            desc_start = command_str.find("Description:")
            
            if title_start > len("Title:") - 1:
                if desc_start != -1:
                    title = command_str[title_start:desc_start].strip().strip(';')
                    desc = command_str[desc_start + len("Description:"):].strip()
                else:
                    title = command_str[title_start:].strip()
                    desc = ""
                
                # Call the add_task tool
                args = {
                    "user_id": str(user_id),
                    "title": title,
                    "description": desc
                }
                
                import asyncio
                return asyncio.run(mcp_task_tools.add_task(args))
        
        elif "[COMMAND:LIST_TASKS]" in command_str:
            # Call the list_tasks tool
            args = {"user_id": str(user_id)}
            
            import asyncio
            return asyncio.run(mcp_task_tools.list_tasks(args))
        
        elif "[COMMAND:COMPLETE_TASK]" in command_str:
            # Extract task ID
            id_start = command_str.find("ID:") + len("ID:")
            if id_start > len("ID:") - 1:
                task_id = command_str[id_start:].strip()
                
                # Call the complete_task tool
                args = {
                    "user_id": str(user_id),
                    "task_id": task_id
                }
                
                import asyncio
                return asyncio.run(mcp_task_tools.complete_task(args))
        
        elif "[COMMAND:DELETE_TASK]" in command_str:
            # Extract task ID
            id_start = command_str.find("ID:") + len("ID:")
            if id_start > len("ID:") - 1:
                task_id = command_str[id_start:].strip()
                
                # Call the delete_task tool
                args = {
                    "user_id": str(user_id),
                    "task_id": task_id
                }
                
                import asyncio
                return asyncio.run(mcp_task_tools.delete_task(args))
        
        elif "[COMMAND:UPDATE_TASK]" in command_str:
            # Extract task ID, title, and description
            id_start = command_str.find("ID:") + len("ID:")
            title_start = command_str.find("Title:")
            desc_start = command_str.find("Description:")
            
            if id_start > len("ID:") - 1:
                if title_start != -1:
                    task_id = command_str[id_start:title_start].strip().strip(';')
                    
                    if desc_start != -1:
                        title = command_str[title_start:desc_start].strip().strip(';')
                        desc = command_str[desc_start + len("Description:"):].strip()
                    else:
                        title = command_str[title_start:].strip()
                        desc = ""
                else:
                    task_id = command_str[id_start:].strip()
                    title = ""
                    desc = ""
                
                # Call the update_task tool
                args = {
                    "user_id": str(user_id),
                    "task_id": task_id,
                    "title": title,
                    "description": desc
                }
                
                import asyncio
                return asyncio.run(mcp_task_tools.update_task(args))
        
        # If command not recognized
        return {"success": False, "error": f"Command not recognized: {command_str}"}


# Create a global instance of the agent
todo_agent = TodoAgent()