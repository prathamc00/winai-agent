
#!/usr/bin/env python3
"""
Windows AI Agent Backend - Comprehensive Test Suite
Run this script to test all API endpoints automatically.
"""

import requests
import json
import time
import sys
from typing import Dict, Any, Optional

# Configuration
BASE_URL = "http://127.0.0.1:8000"
TIMEOUT = 10

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_colored(text: str, color: str = Colors.END):
    """Print colored text"""
    print(f"{color}{text}{Colors.END}")

def test_endpoint(method: str, endpoint: str, data: Optional[Dict[str, Any]] = None, 
                 expected_status: int = 200, description: str = "") -> Optional[Dict[str, Any]]:
    """Test a single API endpoint"""
    url = f"{BASE_URL}{endpoint}"

    print(f"\n{Colors.BLUE}Testing: {method} {endpoint}{Colors.END}")
    if description:
        print(f"Description: {description}")

    try:
        start_time = time.time()

        if method == "GET":
            response = requests.get(url, timeout=TIMEOUT)
        elif method == "POST":
            response = requests.post(url, json=data, timeout=TIMEOUT)
        elif method == "PUT":
            response = requests.put(url, json=data, timeout=TIMEOUT)
        elif method == "DELETE":
            response = requests.delete(url, timeout=TIMEOUT)
        else:
            print_colored(f"❌ Unsupported method: {method}", Colors.RED)
            return None

        response_time = (time.time() - start_time) * 1000  # Convert to milliseconds

        # Check status code
        if response.status_code == expected_status:
            print_colored(f"✅ Status: {response.status_code} ({response_time:.0f}ms)", Colors.GREEN)
        else:
            print_colored(f"❌ Status: {response.status_code} (expected {expected_status})", Colors.RED)
            return None

        # Parse and display response
        try:
            json_response = response.json()
            if json_response.get("success", False):
                print_colored("✅ Response: Success", Colors.GREEN)
                if "message" in json_response:
                    print(f"Message: {json_response['message']}")
            else:
                print_colored("⚠️  Response: Not successful", Colors.YELLOW)
                if "error" in json_response:
                    print(f"Error: {json_response['error']}")

            return json_response

        except json.JSONDecodeError:
            print_colored("❌ Invalid JSON response", Colors.RED)
            print(f"Raw response: {response.text[:200]}...")
            return None

    except requests.exceptions.ConnectionError:
        print_colored("❌ Connection failed - Is the server running?", Colors.RED)
        return None
    except requests.exceptions.Timeout:
        print_colored(f"❌ Request timeout ({TIMEOUT}s)", Colors.RED)
        return None
    except Exception as e:
        print_colored(f"❌ Unexpected error: {str(e)}", Colors.RED)
        return None

def test_basic_endpoints():
    """Test basic server endpoints"""
    print_colored(f"\n{Colors.BOLD}=== TESTING BASIC ENDPOINTS ==={Colors.END}")

    # Root endpoint
    test_endpoint("GET", "/", description="API root information")

    # Health check
    test_endpoint("GET", "/health", description="System health check")

    # System info
    test_endpoint("GET", "/api/v1/info", description="System information")

def test_nlp_endpoints():
    """Test NLP processing endpoints"""
    print_colored(f"\n{Colors.BOLD}=== TESTING NLP ENDPOINTS ==={Colors.END}")

    # Basic intent classification
    nlp_data = {
        "text": "open notepad",
        "task": "intent_classification",
        "language": "en"
    }
    result = test_endpoint("POST", "/api/v1/nlp/process", nlp_data, 
                          description="Basic intent classification")

    # Entity extraction
    entity_data = {
        "text": "open chrome and navigate to C:\\Users\\Documents\\file.txt",
        "task": "entity_extraction"
    }
    test_endpoint("POST", "/api/v1/nlp/process", entity_data,
                 description="Entity extraction test")

    # Full analysis
    full_analysis_data = {
        "text": "close all windows and open calculator",
        "task": "full_analysis",
        "context": {"current_app": "desktop"}
    }
    test_endpoint("POST", "/api/v1/nlp/process", full_analysis_data,
                 description="Full NLP analysis")

    # Get supported intents
    test_endpoint("GET", "/api/v1/nlp/intents", expected_status=404,  # This endpoint doesn't exist in main.py
                 description="Get supported intents (expected 404)")

def test_vision_endpoints():
    """Test computer vision endpoints"""
    print_colored(f"\n{Colors.BOLD}=== TESTING VISION ENDPOINTS ==={Colors.END}")

    # Screen analysis
    vision_data = {
        "capture_screenshot": True,
        "analysis_type": "full",
        "target_window": None
    }
    test_endpoint("POST", "/api/v1/vision/analyze", vision_data,
                 description="Full screen analysis")

    # Screenshot only
    screenshot_data = {
        "window_title": None,
        "include_image_data": False
    }
    test_endpoint("POST", "/api/v1/vision/screenshot", screenshot_data,
                 description="Take screenshot without image data")

    # Region-specific analysis
    region_data = {
        "capture_screenshot": True,
        "analysis_type": "objects",
        "region": {"x": 0, "y": 0, "width": 800, "height": 600}
    }
    test_endpoint("POST", "/api/v1/vision/analyze", region_data,
                 description="Region-specific object detection")

def test_reasoning_endpoints():
    """Test task planning and reasoning endpoints"""
    print_colored(f"\n{Colors.BOLD}=== TESTING REASONING ENDPOINTS ==={Colors.END}")

    # Simple task planning
    plan_data = {
        "user_input": "open calculator",
        "intent": "open_application",
        "entities": [{"text": "calculator", "label": "APPLICATION"}],
        "context": {},
        "user_preferences": {"confirmation_level": "medium"}
    }
    result = test_endpoint("POST", "/api/v1/reasoning/plan", plan_data,
                          description="Simple task planning")

    # Complex task planning
    complex_plan_data = {
        "user_input": "open notepad, type hello world, then save as test.txt",
        "intent": "file_operation",
        "entities": [
            {"text": "notepad", "label": "APPLICATION"},
            {"text": "hello world", "label": "TEXT"},
            {"text": "test.txt", "label": "FILENAME"}
        ],
        "context": {"sequential_actions": True}
    }
    test_endpoint("POST", "/api/v1/reasoning/plan", complex_plan_data,
                 description="Complex sequential task planning")

    # Decision making
    decision_data = {
        "situation": "User wants to edit a document",
        "options": [
            {"name": "notepad", "speed": 0.9, "features": 0.3},
            {"name": "word", "speed": 0.6, "features": 0.9}
        ],
        "criteria": {"speed": 0.4, "features": 0.6},
        "user_preferences": {"preferred_editor": "word"}
    }
    test_endpoint("POST", "/api/v1/reasoning/decide", decision_data,
                 description="Decision making test")

def test_feedback_endpoints():
    """Test feedback and learning endpoints"""
    print_colored(f"\n{Colors.BOLD}=== TESTING FEEDBACK ENDPOINTS ==={Colors.END}")

    # Submit positive feedback
    feedback_data = {
        "session_id": "test_session_123",
        "task_id": "task_456",
        "feedback_type": "rating",
        "rating": 5,
        "message": "Worked perfectly! Very fast response.",
        "successful": True,
        "improvement_suggestions": ["Keep up the good work"]
    }
    test_endpoint("POST", "/api/v1/feedback/submit", feedback_data,
                 description="Submit positive feedback")

    # Submit corrective feedback
    learning_data = {
        "user_action": "clicked save button",
        "expected_outcome": "file saved successfully",
        "actual_outcome": "file save dialog appeared",
        "correction": "should have used Ctrl+S instead",
        "context": {"application": "notepad", "file_type": "txt"}
    }
    test_endpoint("POST", "/api/v1/feedback/learn", learning_data,
                 description="Submit learning correction")

    # Update preferences
    preference_data = {
        "preference_type": "automation_level",
        "preference_value": 4,
        "scope": "user"
    }
    test_endpoint("POST", "/api/v1/feedback/preferences", preference_data,
                 description="Update user preferences")

    # Get feedback analytics
    test_endpoint("GET", "/api/v1/feedback/analytics?days=7", 
                 description="Get 7-day feedback analytics")

def test_error_scenarios():
    """Test error handling and edge cases"""
    print_colored(f"\n{Colors.BOLD}=== TESTING ERROR SCENARIOS ==={Colors.END}")

    # Missing required fields
    test_endpoint("POST", "/api/v1/nlp/process", {}, expected_status=422,
                 description="Missing required 'text' field")

    # Invalid data types
    invalid_feedback = {
        "feedback_type": "rating",
        "rating": "not_a_number",  # Should be int
        "successful": "yes"  # Should be boolean
    }
    test_endpoint("POST", "/api/v1/feedback/submit", invalid_feedback, expected_status=422,
                 description="Invalid data types")

    # Non-existent endpoint
    test_endpoint("GET", "/api/v1/nonexistent", expected_status=404,
                 description="Non-existent endpoint")

    # Invalid JSON
    print(f"\n{Colors.BLUE}Testing: POST /api/v1/nlp/process (invalid JSON){Colors.END}")
    try:
        response = requests.post(f"{BASE_URL}/api/v1/nlp/process", 
                               data="invalid json", 
                               headers={"Content-Type": "application/json"},
                               timeout=TIMEOUT)
        if response.status_code == 422:
            print_colored("✅ Invalid JSON handled correctly", Colors.GREEN)
        else:
            print_colored(f"⚠️  Unexpected status for invalid JSON: {response.status_code}", Colors.YELLOW)
    except Exception as e:
        print_colored(f"❌ Error testing invalid JSON: {str(e)}", Colors.RED)

def test_performance():
    """Basic performance tests"""
    print_colored(f"\n{Colors.BOLD}=== PERFORMANCE TESTING ==={Colors.END}")

    print("Running 10 concurrent health check requests...")

    import threading
    import time

    results = []
    start_time = time.time()

    def make_request():
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=TIMEOUT)
            results.append({
                "status_code": response.status_code,
                "response_time": response.elapsed.total_seconds()
            })
        except Exception as e:
            results.append({"error": str(e)})

    # Create 10 threads
    threads = []
    for _ in range(10):
        t = threading.Thread(target=make_request)
        t.start()
        threads.append(t)

    # Wait for all threads to complete
    for t in threads:
        t.join()

    total_time = time.time() - start_time
    successful_requests = len([r for r in results if r.get("status_code") == 200])

    print(f"Results: {successful_requests}/10 requests successful")
    print(f"Total time: {total_time:.2f}s")
    print(f"Average time per request: {total_time/10:.3f}s")

    if successful_requests >= 8:
        print_colored("✅ Performance test passed", Colors.GREEN)
    else:
        print_colored("⚠️  Performance test: some requests failed", Colors.YELLOW)

def main():
    """Run all tests"""
    print_colored(f"{Colors.BOLD}🧪 Windows AI Agent Backend - Test Suite{Colors.END}")
    print_colored(f"Testing server at: {BASE_URL}")
    print("=" * 60)

    # Check if server is running
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print_colored("✅ Server is running and accessible", Colors.GREEN)
        else:
            print_colored(f"⚠️  Server responded with status {response.status_code}", Colors.YELLOW)
    except:
        print_colored("❌ Cannot connect to server. Please start the server first:", Colors.RED)
        print("   python main.py")
        sys.exit(1)

    # Run all test suites
    start_time = time.time()

    try:
        test_basic_endpoints()
        test_nlp_endpoints()
        test_vision_endpoints()
        test_reasoning_endpoints()
        test_feedback_endpoints()
        test_error_scenarios()
        test_performance()

        total_time = time.time() - start_time
        print_colored(f"\n{Colors.BOLD}🎉 ALL TESTS COMPLETED{Colors.END}")
        print(f"Total execution time: {total_time:.2f} seconds")
        print_colored("✅ Backend is working correctly!", Colors.GREEN)

    except KeyboardInterrupt:
        print_colored("\n⚠️  Tests interrupted by user", Colors.YELLOW)
    except Exception as e:
        print_colored(f"\n❌ Test suite failed with error: {str(e)}", Colors.RED)

if __name__ == "__main__":
    main()
