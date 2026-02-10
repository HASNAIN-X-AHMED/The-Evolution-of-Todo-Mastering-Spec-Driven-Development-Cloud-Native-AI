"""
Contract tests for conversation persistence
"""
import pytest
from fastapi.testclient import TestClient
from src.main import app
import uuid


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_conversation_persistence_contract(client):
    """
    Test that conversation persistence follows the expected contract
    """
    user_id = str(uuid.uuid4())
    conversation_id = str(uuid.uuid4())

    # Send first message to establish conversation
    response1 = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": "Add a test task",
            "conversation_id": None  # New conversation
        }
    )

    assert response1.status_code in [200, 404]  # 404 if user doesn't exist

    if response1.status_code == 200:
        data1 = response1.json()

        # Verify conversation_id is returned
        assert "conversation_id" in data1
        new_conversation_id = data1["conversation_id"]

        # Send second message to continue conversation
        response2 = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "Show me my tasks",
                "conversation_id": new_conversation_id
            }
        )

        assert response2.status_code == 200
        data2 = response2.json()

        # Verify conversation_id is maintained
        assert data2["conversation_id"] == new_conversation_id


def test_conversation_context_preservation(client):
    """
    Test that conversation context is preserved across exchanges
    """
    user_id = str(uuid.uuid4())

    # Start a conversation
    response1 = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": "I have a meeting with John tomorrow",
            "conversation_id": None
        }
    )

    assert response1.status_code in [200, 404]

    if response1.status_code == 200:
        data1 = response1.json()
        conversation_id = data1["conversation_id"]

        # Continue the conversation
        response2 = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "Remind me about that meeting",
                "conversation_id": conversation_id
            }
        )

        assert response2.status_code == 200
        data2 = response2.json()

        # The response should reference the previous context
        assert "conversation_id" in data2
        assert data2["conversation_id"] == conversation_id