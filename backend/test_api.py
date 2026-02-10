import uuid
import requests
import json

# Base URL for the API
BASE_URL = "http://localhost:8080"

def test_api():
    print("Testing Todo AI Chatbot API...")

    # Generate a random UUID for testing
    test_user_id = str(uuid.uuid4())
    print(f"Using test user ID: {test_user_id}")

    # Test the root endpoint
    print("\n1. Testing root endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"Root endpoint: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Error testing root endpoint: {e}")

    # Test the OpenAPI spec
    print("\n2. Testing OpenAPI specification...")
    try:
        response = requests.get(f"{BASE_URL}/openapi.json")
        spec = response.json()
        print(f"OpenAPI spec: {response.status_code} - Title: {spec.get('info', {}).get('title', 'Unknown')}")
    except Exception as e:
        print(f"Error testing OpenAPI spec: {e}")

    # Test chat endpoint with a valid UUID but expect user not found
    print("\n3. Testing chat endpoint (expecting user not found)...")
    try:
        params = {
            "message": "Add a meeting with John tomorrow at 2 PM",
            "conversation_id": None
        }
        response = requests.post(f"{BASE_URL}/api/{test_user_id}/chat", params=params)
        print(f"Chat endpoint: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Error testing chat endpoint: {e}")

if __name__ == "__main__":
    test_api()