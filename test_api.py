"""
Quick test script to verify the API is working
Run this after starting the server
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def print_response(response, title):
    """Helper to print formatted responses"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")


def test_api():
    """Test the Task Manager API"""
    
    print("Starting Task Manager API Tests...")
    
    # Test 1: Root endpoint
    response = requests.get(f"{BASE_URL}/")
    print_response(response, "Test 1: Root Endpoint")
    
    # Test 2: Register a user
    print("\n\nTest 2: Registering a new user...")
    user_data = {
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "testpassword123"
    }
    response = requests.post(f"{BASE_URL}/register", json=user_data)
    print_response(response, "Test 2: User Registration")
    
    # Test 3: Login
    print("\n\nTest 3: Logging in...")
    login_data = {
        "username": "testuser",
        "password": "testpassword123"
    }
    response = requests.post(f"{BASE_URL}/token", data=login_data)
    print_response(response, "Test 3: User Login")
    
    if response.status_code == 200:
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Test 4: Get current user
        print("\n\nTest 4: Getting current user info...")
        response = requests.get(f"{BASE_URL}/users/me", headers=headers)
        print_response(response, "Test 4: Current User")
        
        # Test 5: Create a task
        print("\n\nTest 5: Creating a task...")
        task_data = {
            "title": "Learn FastAPI",
            "description": "Complete the FastAPI tutorial and build an API"
        }
        response = requests.post(f"{BASE_URL}/tasks", json=task_data, headers=headers)
        print_response(response, "Test 5: Create Task")
        
        if response.status_code == 201:
            task_id = response.json()["id"]
            
            # Test 6: Get all tasks
            print("\n\nTest 6: Getting all tasks...")
            response = requests.get(f"{BASE_URL}/tasks", headers=headers)
            print_response(response, "Test 6: Get All Tasks")
            
            # Test 7: Get specific task
            print("\n\nTest 7: Getting specific task...")
            response = requests.get(f"{BASE_URL}/tasks/{task_id}", headers=headers)
            print_response(response, "Test 7: Get Specific Task")
            
            # Test 8: Update task
            print("\n\nTest 8: Updating task...")
            update_data = {
                "title": "Master FastAPI",
                "description": "Become an expert in FastAPI development"
            }
            response = requests.put(f"{BASE_URL}/tasks/{task_id}", json=update_data, headers=headers)
            print_response(response, "Test 8: Update Task")
            
            # Test 9: Mark task as complete
            print("\n\nTest 9: Marking task as complete...")
            response = requests.patch(f"{BASE_URL}/tasks/{task_id}/complete", headers=headers)
            print_response(response, "Test 9: Mark Task Complete")
            
            # Test 10: Delete task
            print("\n\nTest 10: Deleting task...")
            response = requests.delete(f"{BASE_URL}/tasks/{task_id}", headers=headers)
            print_response(response, "Test 10: Delete Task")
    
    print("\n\n" + "="*60)
    print("Tests completed!")
    print("="*60)


if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the API.")
        print("Make sure the server is running on http://localhost:8000")
        print("Start it with: uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\n❌ Error: {e}")
