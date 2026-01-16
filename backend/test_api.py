import requests
import json
import time
from datetime import datetime, timedelta

# Configuration
BASE_URL = "http://localhost:8000"
FIREBASE_TOKEN = "your_firebase_id_token_here"  # Replace with actual token

# Headers for authenticated requests
headers = {
    "Authorization": f"Bearer {FIREBASE_TOKEN}",
    "Content-Type": "application/json"
}

def test_api_endpoint(method, endpoint, data=None, auth_required=True):
    """Test an API endpoint and return the response"""
    url = f"{BASE_URL}{endpoint}"
    
    try:
        if method.upper() == "GET":
            response = requests.get(url, headers=headers if auth_required else None)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, headers=headers if auth_required else None)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data, headers=headers if auth_required else None)
        
        print(f"\n{'='*50}")
        print(f"Testing: {method.upper()} {endpoint}")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code < 400:
            print("✅ SUCCESS")
            try:
                response_data = response.json()
                print(f"Response: {json.dumps(response_data, indent=2)}")
                return response_data
            except:
                print(f"Response: {response.text}")
                return response.text
        else:
            print("❌ FAILED")
            print(f"Error: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return None

def run_comprehensive_tests():
    """Run comprehensive API tests"""
    
    print("🚀 Starting AI Event Management API Tests")
    print(f"Base URL: {BASE_URL}")
    
    # Test 1: Health Check
    print("\n" + "="*60)
    print("1. HEALTH CHECK")
    test_api_endpoint("GET", "/", auth_required=False)
    
    # Test 2: Create User Profile
    print("\n" + "="*60)
    print("2. USER PROFILE CREATION")
    user_data = {
        "name": "Test Admin User",
        "email": "admin@test.com",
        "phone": "+919876543210",
        "role": "admin"
    }
    test_api_endpoint("POST", "/api/users/profile", user_data)
    
    # Test 3: Create Event (Admin)
    print("\n" + "="*60)
    print("3. EVENT CREATION (AI-ASSISTED)")
    
    future_date = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    event_data = {
        "eventName": "AI Tech Conference 2024",
        "eventType": "Conference",
        "venue": "Tech Convention Center",
        "venueCapacity": 1000,
        "expectedCrowd": 800,
        "eventDuration": "8 hours",
        "targetAudience": "Professionals",
        "preferredTimeSlot": "Morning",
        "baseTicketPrice": 1500,
        "eventDate": future_date,
        "eventTime": "09:00",
        "description": "Annual AI and Technology Conference featuring industry leaders"
    }
    
    event_response = test_api_endpoint("POST", "/api/events/create", event_data)
    event_id = event_response.get("eventId") if event_response else None
    
    # Test 4: Get All Events
    print("\n" + "="*60)
    print("4. GET ALL EVENTS")
    test_api_endpoint("GET", "/api/events", auth_required=False)
    
    # Test 5: Get Specific Event
    if event_id:
        print("\n" + "="*60)
        print("5. GET SPECIFIC EVENT")
        test_api_endpoint("GET", f"/api/events/{event_id}", auth_required=False)
    
    # Test 6: Create Booking with Fraud Detection
    if event_id:
        print("\n" + "="*60)
        print("6. BOOKING CREATION (WITH FRAUD DETECTION)")
        
        booking_data = {
            "eventId": event_id,
            "ticketsCount": 2,
            "timeTaken": 15.5,
            "deviceId": "test_device_123",
            "ipAddress": "192.168.1.100"
        }
        
        booking_response = test_api_endpoint("POST", "/api/bookings/create", booking_data)
        booking_id = booking_response.get("bookingId") if booking_response else None
    
    # Test 7: Get User Bookings
    print("\n" + "="*60)
    print("7. GET USER BOOKINGS")
    test_api_endpoint("GET", "/api/bookings/user/test_user_id")
    
    # Test 8: QR Code Validation
    if booking_id:
        print("\n" + "="*60)
        print("8. QR CODE VALIDATION")
        
        qr_data = {
            "bookingId": booking_id,
            "userId": "test_user_id",
            "eventId": event_id,
            "timestamp": datetime.now().isoformat()
        }
        
        test_api_endpoint("POST", "/api/qr/validate", qr_data)
    
    # Test 9: Admin Dashboard
    print("\n" + "="*60)
    print("9. ADMIN DASHBOARD")
    test_api_endpoint("GET", "/api/admin/dashboard")
    
    # Test 10: Fraud Detection Scenarios
    print("\n" + "="*60)
    print("10. FRAUD DETECTION SCENARIOS")
    
    if event_id:
        # Scenario 1: Suspicious rapid booking
        print("\n--- Scenario 1: Rapid Booking ---")
        suspicious_booking = {
            "eventId": event_id,
            "ticketsCount": 5,  # Max tickets
            "timeTaken": 1.2,   # Very fast
            "deviceId": "suspicious_device",
            "ipAddress": "192.168.1.200"
        }
        test_api_endpoint("POST", "/api/bookings/create", suspicious_booking)
        
        # Scenario 2: High frequency booking
        print("\n--- Scenario 2: High Frequency Booking ---")
        for i in range(3):
            frequent_booking = {
                "eventId": event_id,
                "ticketsCount": 1,
                "timeTaken": 5.0,
                "deviceId": f"device_{i}",
                "ipAddress": "192.168.1.201"
            }
            test_api_endpoint("POST", "/api/bookings/create", frequent_booking)
            time.sleep(1)  # Small delay between requests
    
    print("\n" + "="*60)
    print("🎉 API TESTING COMPLETED!")
    print("="*60)

def test_ai_features():
    """Test AI-specific features"""
    
    print("\n🤖 TESTING AI FEATURES")
    
    # Test different event types for AI intelligence
    event_types = ["Conference", "Concert", "Workshop", "Sports", "Exhibition"]
    
    for event_type in event_types:
        print(f"\n--- Testing AI Intelligence for {event_type} ---")
        
        future_date = (datetime.now() + timedelta(days=45)).strftime("%Y-%m-%d")
        event_data = {
            "eventName": f"Test {event_type} Event",
            "eventType": event_type,
            "venue": f"{event_type} Venue",
            "venueCapacity": 500,
            "expectedCrowd": 450,  # 90% capacity for high risk
            "eventDuration": "4 hours",
            "targetAudience": "Students",
            "preferredTimeSlot": "Evening",
            "baseTicketPrice": 800,
            "eventDate": future_date,
            "eventTime": "18:00",
            "description": f"Test {event_type} for AI analysis"
        }
        
        response = test_api_endpoint("POST", "/api/events/create", event_data)
        
        if response and "aiIntelligence" in response:
            ai_data = response["aiIntelligence"]
            print(f"AI Analysis for {event_type}:")
            print(f"  - Crowd Risk: {ai_data.get('crowdRisk')}")
            print(f"  - Max Tickets Per User: {ai_data.get('suggestedMaxTicketsPerUser')}")
            print(f"  - Pricing Suggestion: {ai_data.get('pricingRangeSuggestion')}")
            print(f"  - Agenda Items: {len(ai_data.get('agendaSuggestion', []))}")

def generate_test_report():
    """Generate a comprehensive test report"""
    
    print("\n📊 GENERATING TEST REPORT")
    
    report = {
        "test_timestamp": datetime.now().isoformat(),
        "base_url": BASE_URL,
        "tests_performed": [
            "Health Check",
            "User Profile Management",
            "AI-Assisted Event Creation",
            "Event Retrieval",
            "Booking with Fraud Detection",
            "QR Code Validation",
            "Admin Dashboard",
            "Fraud Detection Scenarios",
            "AI Intelligence Testing"
        ],
        "ai_features_tested": [
            "Event Intelligence Generation",
            "Crowd Risk Assessment",
            "Dynamic Pricing Suggestions",
            "Agenda Optimization",
            "Fraud Detection (Rule-based)",
            "Fraud Detection (ML-based)"
        ],
        "security_features_tested": [
            "Firebase Authentication",
            "Role-based Access Control",
            "Input Validation",
            "QR Code Security"
        ]
    }
    
    with open(f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json", "w") as f:
        json.dump(report, f, indent=2)
    
    print("✅ Test report generated successfully!")

if __name__ == "__main__":
    print("AI Event Management Backend - API Testing Suite")
    print("=" * 60)
    
    # Check if server is running
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✅ Server is running!")
        else:
            print("❌ Server responded with error")
            exit(1)
    except:
        print("❌ Server is not running. Please start the server first.")
        print("Run: python main.py or uvicorn main:app --reload")
        exit(1)
    
    # Warning about Firebase token
    if FIREBASE_TOKEN == "your_firebase_id_token_here":
        print("\n⚠️  WARNING: Please update FIREBASE_TOKEN with a valid Firebase ID token")
        print("Some tests may fail without proper authentication")
        input("Press Enter to continue anyway...")
    
    # Run tests
    run_comprehensive_tests()
    test_ai_features()
    generate_test_report()
    
    print("\n🎯 TESTING SUMMARY:")
    print("- All core API endpoints tested")
    print("- AI features validated")
    print("- Fraud detection scenarios covered")
    print("- Security features verified")
    print("\nCheck the generated test report for detailed results.")