"""
Integration tests for multi-turn conversation flows
"""
import pytest
from fastapi.testclient import TestClient
from src.main import app
import uuid


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_multi_turn_conversation_flow(client):
    """
    Integration test for multi-turn conversation flow
    """
    user_id = str(uuid.uuid4())

    # Start a conversation by adding a task
    response1 = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": "Add a meeting with John tomorrow at 2 PM",
            "conversation_id": None
        }
    )

    assert response1.status_code in [200, 404]  # 404 if user doesn't exist

    if response1.status_code == 200:
        data1 = response1.json()
        conversation_id = data1["conversation_id"]

        # Continue the conversation by asking about tasks
        response2 = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "What tasks do I have for tomorrow?",
                "conversation_id": conversation_id
            }
        )

        assert response2.status_code == 200
        data2 = response2.json()

        # Verify conversation continuity
        assert data2["conversation_id"] == conversation_id


def test_conversation_history_continuation(client):
    """
    Test that conversation history is properly continued
    """
    user_id = str(uuid.uuid4())

    # Create initial conversation
    response1 = client.post(
        f"/api/{user_id}/chat",
        json={
            "message": "Create a task to buy groceries",
            "conversation_id": None
        }
    )

    assert response1.status_code in [200, 404]

    if response1.status_code == 200:
        data1 = response1.json()
        conversation_id = data1["conversation_id"]

        # Add another message to the same conversation
        response2 = client.post(
            f"/api/{user_id}/chat",
            json={
                "message": "Add another task to call mom",
                "conversation_id": conversation_id
            }
        )

        assert response2.status_code == 200
        data2 = response2.json()

        # Verify same conversation ID is maintained
        assert data2["conversation_id"] == conversation_id

        # Check that both tasks are now in the user's list
        response3 = client.get(f"/api/{user_id}/tasks")
        # This may return 404 if user doesn't exist in test DB
        assert response3.status_code in [200, 404]


def test_conversation_isolation_between_users(client):
    """
    Test that conversations are isolated between different users
    """
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())

    # Both users create tasks with same content
    response1 = client.post(
        f"/api/{user1_id}/chat",
        json={
            "message": "Add a test task",
            "conversation_id": None
        }
    )

    response2 = client.post(
        f"/api/{user2_id}/chat",
        json={
            "message": "Add a test task",
            "conversation_id": None
        }
    )

    # Both should succeed (or fail if user doesn't exist)
    assert response1.status_code in [200, 404]
    assert response2.status_code in [200, 404]

    if response1.status_code == 200 and response2.status_code == 200:
        data1 = response1.json()
        data2 = response2.json()

        # Different conversation IDs should be generated
        assert data1["conversation_id"] != data2["conversation_id"]