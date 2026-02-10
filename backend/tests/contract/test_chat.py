"""
Contract tests for the chat endpoint
"""
import pytest
from fastapi.testclient import TestClient
from src.main import app
import uuid


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_chat_endpoint_contract(client):
    """
    Test that the chat endpoint follows the expected contract:
    - Accepts user_id, message, and conversation_id
    - Returns response, conversation_id, and task_operation_result
    """
    user_id = str(uuid.uuid4())
    message = "Add a test task"
    conversation_id = str(uuid.uuid4())

    response = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": message,
            "conversation_id": conversation_id
        }
    )

    # Should return 200 OK (or 404 if user doesn't exist, but structure should be the same)
    assert response.status_code in [200, 404]

    if response.status_code == 200:
        data = response.json()

        # Verify response structure
        assert "response" in data
        assert "conversation_id" in data
        assert "task_operation_result" in data

        # Verify field types
        assert isinstance(data["response"], str)
        assert isinstance(data["conversation_id"], str)
        assert isinstance(data["task_operation_result"], dict)

        # Verify task_operation_result structure
        task_result = data["task_operation_result"]
        assert "operation" in task_result
        assert "task_id" in task_result
        assert "success" in task_result
        assert "message" in task_result


def test_chat_endpoint_required_fields(client):
    """
    Test that the chat endpoint properly handles required fields
    """
    user_id = str(uuid.uuid4())

    # Test with minimal required fields
    response = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": "Test message",
            "conversation_id": None
        }
    )

    # Should return 200 OK or 404 if user doesn't exist
    assert response.status_code in [200, 404]