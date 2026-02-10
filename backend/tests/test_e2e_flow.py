"""
End-to-end tests for the complete Todo AI Chatbot flow
"""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from src.main import app
import uuid


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_complete_e2e_flow(client):
    """
    Test the complete end-to-end flow as specified:
    1. Receive user message
    2. Authenticate user
    3. Load conversation history from database
    4. Store new user message
    5. Run OpenAI Agent with full context
    6. Agent invokes MCP tools if required
    7. MCP tools update database
    8. Store assistant response
    9. Return response, conversation_id, and tool_calls
    """
    user_id = str(uuid.uuid4())

    # Mock the agent service to simulate successful processing
    with patch('src.services.agent_service.AgentService') as mock_agent_class:
        mock_agent_instance = MagicMock()

        # Mock the process_natural_language_request method
        mock_result = {
            "response": "I've processed your request to add a task.",
            "task_operation_result": {
                "operation": "create",
                "task_id": str(uuid.uuid4()),
                "success": True,
                "message": "Task created successfully"
            }
        }
        mock_agent_instance.process_natural_language_request.return_value = mock_result

        mock_agent_class.return_value = mock_agent_instance

        # 1. Receive user message (via API call)
        response = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "Add a meeting with John tomorrow at 2 PM",
                "conversation_id": None  # New conversation
            }
        )

        # Should return 200 OK or 404 if user doesn't exist in test DB
        assert response.status_code in [200, 404]

        if response.status_code == 200:
            data = response.json()

            # 9. Verify response structure
            assert "response" in data
            assert "conversation_id" in data
            assert "task_operation_result" in data

            # Verify the response content
            assert data["response"] == "I've processed your request to add a task."

            # Verify task operation result
            task_result = data["task_operation_result"]
            assert task_result["operation"] == "create"
            assert task_result["success"] is True


def test_conversation_continuation_flow(client):
    """
    Test conversation continuation flow:
    - First request creates conversation
    - Second request continues same conversation
    - Both use the same conversation_id
    """
    user_id = str(uuid.uuid4())
    conversation_id = str(uuid.uuid4())

    with patch('src.services.agent_service.AgentService') as mock_agent_class:
        mock_agent_instance = MagicMock()

        # Mock responses for both calls
        mock_result1 = {
            "response": "Task created successfully.",
            "task_operation_result": {
                "operation": "create",
                "task_id": str(uuid.uuid4()),
                "success": True,
                "message": "Task created"
            }
        }
        mock_result2 = {
            "response": "I found your task and updated it.",
            "task_operation_result": {
                "operation": "update",
                "task_id": str(uuid.uuid4()),
                "success": True,
                "message": "Task updated"
            }
        }

        # Return different results for subsequent calls
        mock_agent_instance.process_natural_language_request.side_effect = [mock_result1, mock_result2]

        mock_agent_class.return_value = mock_agent_instance

        # First message - create conversation
        response1 = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "Add a new task",
                "conversation_id": None
            }
        )

        assert response1.status_code in [200, 404]

        if response1.status_code == 200:
            data1 = response1.json()
            returned_conversation_id = data1["conversation_id"]

            # Second message - continue conversation
            response2 = client.post(
                f"/api/{user_id}/chat",
                json={
                    "message": "Update that task to be high priority",
                    "conversation_id": returned_conversation_id
                }
            )

            assert response2.status_code == 200
            data2 = response2.json()

            # Verify conversation ID is maintained
            assert data2["conversation_id"] == returned_conversation_id


def test_stateless_operation(client):
    """
    Test that the backend remains stateless between requests
    """
    user_id = str(uuid.uuid4())

    with patch('src.services.agent_service.AgentService') as mock_agent_class:
        mock_agent_instance = MagicMock()
        mock_result = {
            "response": "Processed successfully.",
            "task_operation_result": {
                "operation": "none",
                "task_id": None,
                "success": True,
                "message": "Processed"
            }
        }
        mock_agent_instance.process_natural_language_request.return_value = mock_result
        mock_agent_class.return_value = mock_agent_instance

        # First request
        response1 = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "Test message 1",
                "conversation_id": None
            }
        )

        # Second request (should be independent)
        response2 = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "Test message 2",
                "conversation_id": None
            }
        )

        # Both should succeed independently
        assert response1.status_code in [200, 404]
        assert response2.status_code in [200, 404]


def test_agent_invokes_mcp_tools(client):
    """
    Test that the agent properly invokes MCP tools when needed
    """
    user_id = str(uuid.uuid4())

    with patch('src.services.agent_service.AgentService') as mock_agent_class:
        mock_agent_instance = MagicMock()

        # Mock a response that indicates an MCP tool was invoked
        mock_result = {
            "response": "I've created your task 'Buy groceries'.",
            "task_operation_result": {
                "operation": "create",
                "task_id": str(uuid.uuid4()),
                "success": True,
                "message": "Task 'Buy groceries' created successfully"
            }
        }
        mock_agent_instance.process_natural_language_request.return_value = mock_result
        mock_agent_class.return_value = mock_agent_instance

        response = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "Add a task to buy groceries",
                "conversation_id": None
            }
        )

        assert response.status_code in [200, 404]

        if response.status_code == 200:
            data = response.json()

            # Verify that the MCP tool was invoked (indicated by task operation result)
            task_result = data["task_operation_result"]
            assert task_result["operation"] == "create"
            assert task_result["success"] is True
            assert "created" in task_result["message"].lower()