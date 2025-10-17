"""
Test script for LLM Code Deployment Project
Tests both Round 1 (build) and Round 2 (revise) functionality
"""

import requests
import json
import time
import os
from dotenv import load_dotenv

load_dotenv()

# Configuration
API_BASE_URL = "http://localhost:8000"
SECRET = os.getenv("SECRET", "akshit#2002")
TEST_EMAIL = "test@example.com"


def print_section(title):
    """Print a formatted section header."""
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}\n")


def test_health_check():
    """Test the health check endpoint."""
    print_section("Testing Health Check")
    
    response = requests.get(f"{API_BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return response.status_code == 200


def test_status():
    """Test the status endpoint."""
    print_section("Testing Status Endpoint")
    
    response = requests.get(f"{API_BASE_URL}/status")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return response.status_code == 200


def test_round_1():
    """Test Round 1: Build and deploy a new project."""
    print_section("Testing Round 1: Build & Deploy")
    
    # Create a unique task ID based on timestamp
    timestamp = int(time.time())
    task_id = f"test-hello-world-{timestamp}"
    
    payload = {
        "email": TEST_EMAIL,
        "secret": SECRET,
        "task": task_id,
        "round": 1,
        "nonce": f"nonce-{timestamp}",
        "brief": "Create a simple hello world page with Bootstrap 5. Display 'Hello, World!' in a centered card with a blue button that shows an alert when clicked.",
        "checks": [
            "Repo has MIT license",
            "README.md is professional",
            "Page loads Bootstrap 5 from CDN",
            "Page displays 'Hello, World!' text",
            "Page has a button that shows alert on click"
        ],
        "evaluation_url": "https://httpbin.org/post",
        "attachments": []
    }
    
    print(f"Task ID: {task_id}")
    print(f"Sending request to: {API_BASE_URL}/api-endpoint")
    print(f"\nPayload:")
    print(json.dumps(payload, indent=2))
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/api-endpoint",
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=300  # 5 minute timeout for LLM + GitHub operations
        )
        
        print(f"\nStatus Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print(f"\n✅ Round 1 SUCCESS!")
            print(f"📦 Task: {task_id}")
            print(f"🔗 Check GitHub for the new repository")
            return task_id
        else:
            print(f"\n❌ Round 1 FAILED")
            return None
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None


def test_round_2(task_id):
    """Test Round 2: Modify an existing project."""
    if not task_id:
        print("\n⚠️ Skipping Round 2 - No task ID from Round 1")
        return False
    
    print_section("Testing Round 2: Modify Project")
    
    timestamp = int(time.time())
    
    payload = {
        "email": TEST_EMAIL,
        "secret": SECRET,
        "task": task_id,
        "round": 2,
        "nonce": f"nonce-round2-{timestamp}",
        "brief": "Add a counter that increments each time the button is clicked. Display the count below the button.",
        "checks": [
            "README.md is updated",
            "Page still has the button",
            "Page displays a counter",
            "Counter increments on button click"
        ],
        "evaluation_url": "https://httpbin.org/post",
        "attachments": []
    }
    
    print(f"Task ID: {task_id}")
    print(f"Sending modification request...")
    print(f"\nPayload:")
    print(json.dumps(payload, indent=2))
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/api-endpoint",
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=300
        )
        
        print(f"\nStatus Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print(f"\n✅ Round 2 SUCCESS!")
            print(f"📦 Task: {task_id}")
            print(f"🔗 Check GitHub for the updated repository")
            return True
        else:
            print(f"\n❌ Round 2 FAILED")
            return False
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False


def test_invalid_secret():
    """Test request with invalid secret."""
    print_section("Testing Invalid Secret")
    
    payload = {
        "email": TEST_EMAIL,
        "secret": "wrong_secret",
        "task": "test-invalid",
        "round": 1,
        "nonce": "test-nonce",
        "brief": "Test project",
        "checks": ["Test check"],
        "evaluation_url": "https://httpbin.org/post",
        "attachments": []
    }
    
    response = requests.post(
        f"{API_BASE_URL}/api-endpoint",
        headers={"Content-Type": "application/json"},
        json=payload
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 403:
        print("\n✅ Invalid secret correctly rejected!")
        return True
    else:
        print("\n❌ Invalid secret should return 403")
        return False


def test_missing_fields():
    """Test request with missing required fields."""
    print_section("Testing Missing Required Fields")
    
    payload = {
        "email": TEST_EMAIL,
        "secret": SECRET,
        # Missing required fields
    }
    
    response = requests.post(
        f"{API_BASE_URL}/api-endpoint",
        headers={"Content-Type": "application/json"},
        json=payload
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 400:
        print("\n✅ Missing fields correctly rejected!")
        return True
    else:
        print("\n❌ Missing fields should return 400")
        return False


def run_all_tests():
    """Run all tests in sequence."""
    print("\n" + "=" * 60)
    print("  LLM CODE DEPLOYMENT - TEST SUITE")
    print("=" * 60)
    
    results = {
        "Health Check": False,
        "Status Check": False,
        "Invalid Secret": False,
        "Missing Fields": False,
        "Round 1": False,
        "Round 2": False
    }
    
    # Basic tests
    results["Health Check"] = test_health_check()
    time.sleep(1)
    
    results["Status Check"] = test_status()
    time.sleep(1)
    
    results["Invalid Secret"] = test_invalid_secret()
    time.sleep(1)
    
    results["Missing Fields"] = test_missing_fields()
    time.sleep(1)
    
    # Integration tests
    task_id = test_round_1()
    results["Round 1"] = task_id is not None
    
    if task_id:
        # Wait a bit for Round 1 to complete
        print("\n⏳ Waiting 30 seconds for Round 1 to complete...")
        time.sleep(30)
        results["Round 2"] = test_round_2(task_id)
    
    # Print summary
    print_section("TEST RESULTS SUMMARY")
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:.<40} {status}")
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    
    print(f"\n{passed_tests}/{total_tests} tests passed")
    
    if passed_tests == total_tests:
        print("\n🎉 ALL TESTS PASSED!")
    else:
        print(f"\n⚠️ {total_tests - passed_tests} test(s) failed")


if __name__ == "__main__":
    print("\n🚀 Starting LLM Code Deployment Test Suite...")
    print(f"📡 API Base URL: {API_BASE_URL}")
    print(f"🔐 Using SECRET from .env file")
    print(f"📧 Test Email: {TEST_EMAIL}")
    
    # Check if server is running
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Server is running!")
        else:
            print("⚠️ Server responded but status is not healthy")
    except Exception as e:
        print(f"❌ Cannot connect to server: {e}")
        print(f"\n💡 Make sure the server is running:")
        print(f"   python app.py")
        exit(1)
    
    input("\nPress Enter to start tests...")
    run_all_tests()
    
    print("\n✨ Test suite completed!")
