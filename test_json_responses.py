import requests
import json

# Test the API endpoints to ensure they return JSON
base_url = "http://127.0.0.1:8000"  # Updated to match run_server.py port



def test_json_response(url, method='GET', data=None, headers=None):
    """Test that an endpoint returns valid JSON"""
    try:
        if method.upper() == 'GET':
            response = requests.get(url, headers=headers)
        elif method.upper() == 'POST':
            response = requests.post(url, json=data, headers=headers)

        print(f"Status: {response.status_code}")
        print(f"Content-Type: {response.headers.get('content-type')}")

        # Test that response can be parsed as JSON
        json_data = response.json()
        print(f"Response: {json_data}")

        # Verify it's a dictionary with 'detail' field for errors
        if isinstance(json_data, dict):
            if 'detail' in json_data:
                print(f"✓ Contains 'detail' field: {json_data['detail']}")
            else:
                print("⚠ Missing 'detail' field but response is valid JSON")
        else:
            print("⚠ Response is not a dictionary")

        print("PASS: Response is valid JSON\n")
        return True
    except json.JSONDecodeError as e:
        print(f"FAIL: Invalid JSON response - {e}")
        print(f"Raw response: {response.text}")
        return False
    except Exception as e:
        print(f"FAIL: Error testing endpoint - {e}")
        return False


print("Testing health endpoint...")
test_json_response(f"{base_url}/health")


print("Testing protected endpoint (should return 401 as JSON)...")
test_json_response(f"{base_url}/api/todos", headers={"Authorization": "Bearer invalid"})


print("Testing signup validation (should return validation errors as JSON)...")
test_json_response(f"{base_url}/api/auth/signup", method='POST',
                  data={"invalid": "data"},
                  headers={"Content-Type": "application/json"})


print("Testing signup with empty data (should return validation errors as JSON)...")
test_json_response(f"{base_url}/api/auth/signup", method='POST',
                  data={},
                  headers={"Content-Type": "application/json"})


print("All tests completed! JSON parsing should now be safe.")