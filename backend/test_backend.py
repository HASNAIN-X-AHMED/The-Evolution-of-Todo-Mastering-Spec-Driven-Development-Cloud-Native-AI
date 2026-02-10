"""
Test script to verify the backend functionality
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health check: {response.status_code} - {response.json()}")
        return True
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def test_signup():
    """Test signup endpoint"""
    try:
        signup_data = {
            "email": "test@example.com",
            "password": "password123"
        }
        response = requests.post(f"{BASE_URL}/api/auth/signup", json=signup_data)
        print(f"Signup: {response.status_code} - {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Signup failed: {e}")
        return False

def test_chat():
    """Test chat endpoint"""
    try:
        chat_data = {
            "message": "Hello, how are you?"
        }
        response = requests.post(f"{BASE_URL}/api/chat", json=chat_data)
        print(f"Chat: {response.status_code} - {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Chat failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing backend functionality...")
    
    # Test health endpoint
    health_ok = test_health()
    
    if health_ok:
        # Test signup
        signup_ok = test_signup()
        
        # Test chat
        chat_ok = test_chat()
        
        print("\nTest Summary:")
        print(f"- Health check: {'PASS' if health_ok else 'FAIL'}")
        print(f"- Signup: {'PASS' if signup_ok else 'FAIL'}")
        print(f"- Chat: {'PASS' if chat_ok else 'FAIL'}")
        
        if all([health_ok, signup_ok, chat_ok]):
            print("\nAll tests passed! ✅")
        else:
            print("\nSome tests failed! ❌")
    else:
        print("Server is not running. Please start the server first.")