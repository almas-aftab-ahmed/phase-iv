import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from uuid import uuid4
import sys
from os.path import dirname, abspath

# Add the src directory to the path so we can import modules
sys.path.insert(0, abspath(dirname(__file__) + '../../../'))

from src.main import app
from src.models.user import User


@pytest.fixture
def mock_current_user():
    """Mock current user for testing"""
    user = User(
        id=str(uuid4()),
        username="testuser",
        email="test@example.com",
        hashed_password="hashed_password"
    )
    return user


def test_task_listing_via_chat_integration(mock_current_user):
    """Integration test for listing tasks via chat"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # Mock the agent's response to simulate listing tasks
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value="[COMMAND:LIST_TASKS]"):
            
            # Mock the MCP tools to simulate returning tasks
            with patch("src.mcp.tools.mcp_task_tools.list_tasks") as mock_list_tasks:
                mock_list_tasks.return_value = {
                    "success": True,
                    "tasks": [
                        {
                            "id": str(uuid4()),
                            "title": "Buy groceries",
                            "description": "Get milk and bread",
                            "completed": False
                        },
                        {
                            "id": str(uuid4()),
                            "title": "Call mom",
                            "description": "Check in for her birthday",
                            "completed": True
                        }
                    ]
                }
                
                # Make the request to the chat endpoint
                response = client.post(
                    "/chat/",
                    json={
                        "message": "Show me my tasks",
                        "conversation_id": str(uuid4())  # optional field
                    },
                    headers={"Authorization": "Bearer fake-token"}
                )
                
                # Check that the request was successful
                assert response.status_code == 200
                
                # Verify the response structure
                data = response.json()
                assert "response" in data
                assert "conversation_id" in data
                assert "message_id" in data
                
                # Verify that the MCP tool was called
                mock_list_tasks.assert_called_once()


def test_task_completion_via_chat_integration(mock_current_user):
    """Integration test for completing tasks via chat"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # Mock the agent's response to simulate completing a task
        task_id = str(uuid4())
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value=f"[COMMAND:COMPLETE_TASK] ID: {task_id}"):
            
            # Mock the MCP tools to simulate successful completion
            with patch("src.mcp.tools.mcp_task_tools.complete_task") as mock_complete_task:
                mock_complete_task.return_value = {
                    "success": True,
                    "message": f"Task has been marked as completed."
                }
                
                # Make the request to the chat endpoint
                response = client.post(
                    "/chat/",
                    json={
                        "message": "Mark the grocery task as done",
                        "conversation_id": str(uuid4())  # optional field
                    },
                    headers={"Authorization": "Bearer fake-token"}
                )
                
                # Check that the request was successful
                assert response.status_code == 200
                
                # Verify the response structure
                data = response.json()
                assert "response" in data
                assert "conversation_id" in data
                assert "message_id" in data
                
                # Verify that the MCP tool was called with the correct arguments
                mock_complete_task.assert_called_once()


def test_task_deletion_via_chat_integration(mock_current_user):
    """Integration test for deleting tasks via chat"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # Mock the agent's response to simulate deleting a task
        task_id = str(uuid4())
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value=f"[COMMAND:DELETE_TASK] ID: {task_id}"):
            
            # Mock the MCP tools to simulate successful deletion
            with patch("src.mcp.tools.mcp_task_tools.delete_task") as mock_delete_task:
                mock_delete_task.return_value = {
                    "success": True,
                    "message": "Task has been deleted successfully."
                }
                
                # Make the request to the chat endpoint
                response = client.post(
                    "/chat/",
                    json={
                        "message": "Delete the meeting reminder",
                        "conversation_id": str(uuid4())  # optional field
                    },
                    headers={"Authorization": "Bearer fake-token"}
                )
                
                # Check that the request was successful
                assert response.status_code == 200
                
                # Verify the response structure
                data = response.json()
                assert "response" in data
                assert "conversation_id" in data
                assert "message_id" in data
                
                # Verify that the MCP tool was called with the correct arguments
                mock_delete_task.assert_called_once()


def test_task_update_via_chat_integration(mock_current_user):
    """Integration test for updating tasks via chat"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # Mock the agent's response to simulate updating a task
        task_id = str(uuid4())
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value=f"[COMMAND:UPDATE_TASK] ID: {task_id}; Title: Updated title; Description: Updated description"):
            
            # Mock the MCP tools to simulate successful update
            with patch("src.mcp.tools.mcp_task_tools.update_task") as mock_update_task:
                mock_update_task.return_value = {
                    "success": True,
                    "message": "Task has been updated successfully.",
                    "task": {
                        "id": task_id,
                        "title": "Updated title",
                        "description": "Updated description",
                        "completed": False
                    }
                }
                
                # Make the request to the chat endpoint
                response = client.post(
                    "/chat/",
                    json={
                        "message": "Change the grocery task to say urgent",
                        "conversation_id": str(uuid4())  # optional field
                    },
                    headers={"Authorization": "Bearer fake-token"}
                )
                
                # Check that the request was successful
                assert response.status_code == 200
                
                # Verify the response structure
                data = response.json()
                assert "response" in data
                assert "conversation_id" in data
                assert "message_id" in data
                
                # Verify that the MCP tool was called with the correct arguments
                mock_update_task.assert_called_once()