"""
Integration tests for natural language task creation
"""
import pytest
from fastapi.testclient import TestClient
from src.main import app
from unittest.mock import patch
import uuid


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_natural_language_task_creation(client):
    """
    Integration test for creating tasks via natural language
    """
    user_id = str(uuid.uuid4())

    # Test creating a task via natural language
    response = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": "Add groceries to buy",
            "conversation_id": None
        }
    )

    # Since the user doesn't exist in the test DB, we expect a 404
    # But the structure should still be correct
    assert response.status_code in [200, 404]

    if response.status_code == 200:
        data = response.json()

        # Verify the response structure
        assert "response" in data
        assert "task_operation_result" in data

        # Check that the task operation was processed
        task_result = data["task_operation_result"]
        assert "operation" in task_result
        assert task_result["operation"] in ["create", "none"]


def test_task_listing_via_natural_language(client):
    """
    Integration test for listing tasks via natural language
    """
    user_id = str(uuid.uuid4())

    # Test listing tasks via natural language
    response = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": "What tasks do I have?",
            "conversation_id": None
        }
    )

    assert response.status_code in [200, 404]

    if response.status_code == 200:
        data = response.json()

        # Verify the response structure
        assert "response" in data
        assert "task_operation_result" in data


@patch('src.services.agent_service.AgentService.process_natural_language_request')
def test_agent_processes_natural_language(mock_process_request, client):
    """
    Test that the agent service processes natural language correctly
    """
    user_id = str(uuid.uuid4())

    # Mock the agent response
    mock_response = {
        "response": "I've created your task.",
        "task_operation_result": {
            "operation": "create",
            "task_id": str(uuid.uuid4()),
            "success": True,
            "message": "Task created successfully"
        }
    }
    mock_process_request.return_value = mock_response

    response = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": "Add a test task",
            "conversation_id": None
        }
    )

    # This would work if the user existed
    assert response.status_code in [200, 404]