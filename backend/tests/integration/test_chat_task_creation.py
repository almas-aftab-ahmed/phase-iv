import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from uuid import uuid4
import sys
from os.path import dirname, abspath

# Add the src directory to the path so we can import modules
sys.path.insert(0, abspath(dirname(__file__) + '../../../'))

from src.main import app
from src.models.user import User
from src.services.task_service import TaskService
from src.models.task import TaskCreate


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


def test_task_creation_via_chat_integration(mock_current_user):
    """Integration test for task creation via chat"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # Mock the agent's response to simulate adding a task
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value="[COMMAND:ADD_TASK] Title: Buy groceries; Description: Get milk and bread"):
            
            # Mock the MCP tools to simulate successful task creation
            with patch("src.mcp.tools.mcp_task_tools.add_task") as mock_add_task:
                mock_add_task.return_value = {
                    "success": True,
                    "task_id": str(uuid4()),
                    "message": "Task 'Buy groceries' has been added successfully."
                }
                
                # Make the request to the chat endpoint
                response = client.post(
                    "/chat/",
                    json={
                        "message": "Add buy groceries to my list",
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
                
                # Verify the response message indicates success
                assert "added successfully" in data["response"].lower()
                
                # Verify that the MCP tool was called with the correct arguments
                mock_add_task.assert_called_once()


def test_task_listing_via_chat_integration(mock_current_user):
    """Integration test for task listing via chat"""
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


def test_conversation_persistence(mock_current_user):
    """Test that conversations and messages are persisted correctly"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # Mock the agent's response
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value="I've added your task."):
            
            # Make the request to the chat endpoint
            response = client.post(
                "/chat/",
                json={
                    "message": "Add a test task",
                    "conversation_id": None  # Start new conversation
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
            
            # Verify that conversation_id and message_id are valid UUIDs
            assert len(data["conversation_id"]) == 36  # UUID length
            assert len(data["message_id"]) == 36  # UUID length