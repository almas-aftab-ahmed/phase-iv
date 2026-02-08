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


def test_context_aware_conversation_integration(mock_current_user):
    """Integration test for context-aware conversations"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # First, add a task
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value="[COMMAND:ADD_TASK] Title: Grocery shopping; Description: Buy milk and bread"):
            
            with patch("src.mcp.tools.mcp_task_tools.add_task") as mock_add_task:
                task_id = str(uuid4())
                mock_add_task.return_value = {
                    "success": True,
                    "task_id": task_id,
                    "message": "Task 'Grocery shopping' has been added successfully."
                }
                
                # Add the first task
                response1 = client.post(
                    "/chat/",
                    json={
                        "message": "Add grocery shopping to my list",
                        "conversation_id": None  # Start new conversation
                    },
                    headers={"Authorization": "Bearer fake-token"}
                )
                
                assert response1.status_code == 200
                data1 = response1.json()
                conversation_id = data1["conversation_id"]
                
                # Now try to complete "it" (referring to the last task)
                with patch("src.agents.todo_agent.todo_agent.process_message", 
                           return_value="[COMMAND:COMPLETE_TASK] ID: " + task_id):
                    
                    with patch("src.mcp.tools.mcp_task_tools.complete_task") as mock_complete_task:
                        mock_complete_task.return_value = {
                            "success": True,
                            "message": "Task has been marked as completed."
                        }
                        
                        # Complete the task using context reference
                        response2 = client.post(
                            "/chat/",
                            json={
                                "message": "mark it done",  # refers to the last task
                                "conversation_id": conversation_id
                            },
                            headers={"Authorization": "Bearer fake-token"}
                        )
                        
                        assert response2.status_code == 200
                        
                        # Verify that the complete_task tool was called
                        mock_complete_task.assert_called_once()


def test_context_aware_with_multiple_tasks(mock_current_user):
    """Test context awareness with multiple tasks in conversation"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # First, add multiple tasks
        task_ids = [str(uuid4()), str(uuid4())]
        
        # Add first task
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value="[COMMAND:ADD_TASK] Title: Meeting prep; Description: Prepare slides"):
            
            with patch("src.mcp.tools.mcp_task_tools.add_task") as mock_add_task:
                mock_add_task.return_value = {
                    "success": True,
                    "task_id": task_ids[0],
                    "message": "Task 'Meeting prep' has been added successfully."
                }
                
                response1 = client.post(
                    "/chat/",
                    json={
                        "message": "Add meeting prep to my list",
                        "conversation_id": None
                    },
                    headers={"Authorization": "Bearer fake-token"}
                )
                
                assert response1.status_code == 200
                data1 = response1.json()
                conversation_id = data1["conversation_id"]
                
                # Add second task
                with patch("src.agents.todo_agent.todo_agent.process_message", 
                           return_value="[COMMAND:ADD_TASK] Title: Call John; Description: Discuss project timeline"):
                    
                    with patch("src.mcp.tools.mcp_task_tools.add_task") as mock_add_task2:
                        mock_add_task2.return_value = {
                            "success": True,
                            "task_id": task_ids[1],
                            "message": "Task 'Call John' has been added successfully."
                        }
                        
                        response2 = client.post(
                            "/chat/",
                            json={
                                "message": "Add call John to my list",
                                "conversation_id": conversation_id
                            },
                            headers={"Authorization": "Bearer fake-token"}
                        )
                        
                        assert response2.status_code == 200
                        
                        # Now update "the first one" (should refer to the meeting prep task)
                        with patch("src.agents.todo_agent.todo_agent.process_message", 
                                   return_value="[COMMAND:UPDATE_TASK] ID: " + task_ids[0] + "; Title: URGENT Meeting prep; Description: Prepare slides ASAP"):
                            
                            with patch("src.mcp.tools.mcp_task_tools.update_task") as mock_update_task:
                                mock_update_task.return_value = {
                                    "success": True,
                                    "message": "Task has been updated successfully.",
                                    "task": {
                                        "id": task_ids[0],
                                        "title": "URGENT Meeting prep",
                                        "description": "Prepare slides ASAP",
                                        "completed": False
                                    }
                                }
                                
                                response3 = client.post(
                                    "/chat/",
                                    json={
                                        "message": "update the first one to say URGENT",
                                        "conversation_id": conversation_id
                                    },
                                    headers={"Authorization": "Bearer fake-token"}
                                )
                                
                                assert response3.status_code == 200
                                
                                # Verify that the update_task tool was called for the first task
                                mock_update_task.assert_called_once()
                                # Verify the call was made with the first task's ID
                                args, kwargs = mock_update_task.call_args
                                assert args[0]['task_id'] == task_ids[0]


def test_conversation_context_storage(mock_current_user):
    """Test that conversation context is properly stored and retrieved"""
    with patch("src.api.auth.get_current_user", return_value=mock_current_user):
        # Start a conversation
        with patch("src.agents.todo_agent.todo_agent.process_message", 
                   return_value="I've added your task."):
            
            response1 = client.post(
                "/chat/",
                json={
                    "message": "Add a test task",
                    "conversation_id": None
                },
                headers={"Authorization": "Bearer fake-token"}
            )
            
            assert response1.status_code == 200
            data1 = response1.json()
            conversation_id = data1["conversation_id"]
            
            # Verify conversation ID is returned
            assert conversation_id is not None
            
            # Continue the conversation
            response2 = client.post(
                "/chat/",
                json={
                    "message": "Tell me again what we discussed",
                    "conversation_id": conversation_id
                },
                headers={"Authorization": "Bearer fake-token"}
            )
            
            assert response2.status_code == 200
            data2 = response2.json()
            
            # Verify the same conversation ID is used
            assert data2["conversation_id"] == conversation_id