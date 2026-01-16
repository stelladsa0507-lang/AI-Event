from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import firebase_admin
from firebase_admin import credentials, firestore, auth
import numpy as np
from sklearn.ensemble import IsolationForest
import qrcode
import io
import base64
from datetime import datetime, timedelta
import uuid
import json
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize Firebase Admin
if not firebase_admin._apps:
    # Try to find Firebase service account file
    firebase_key_path = "firebase-service-account.json"
    if os.path.exists(firebase_key_path):
        cred = credentials.Certificate(firebase_key_path)
        firebase_admin.initialize_app(cred)
        print("✅ Firebase initialized successfully")
    else:
        print("❌ Firebase service account file not found!")
        print("Please create firebase-service-account.json in the backend directory")
        # Initialize with mock credentials for development
        firebase_admin.initialize_app()
        print("⚠️ Running without Firebase (some features will not work)")

try:
    db = firestore.client()
    # Test Firestore connection
    test_ref = db.collection("test").document("ping")
    test_ref.set({"status": "connected", "timestamp": datetime.now().isoformat()})
    print("🔥 Firestore connected successfully")
except Exception as e:
    print("❌ Firestore connection failed:", e)
    print("⚠️ Some features may not work without Firestore")
    db = None

app = FastAPI(title="AI Event Management API", version="1.0.0")
security = HTTPBearer()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://localhost:8080", "http://192.168.1.6:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Models
class EventInput(BaseModel):
    eventName: str
    eventType: str
    venue: str
    venueCapacity: int
    expectedCrowd: int
    eventDuration: str
    targetAudience: str
    preferredTimeSlot: str
    baseTicketPrice: float
    eventDate: str
    eventTime: str
    description: str

class BookingInput(BaseModel):
    eventId: str
    ticketsCount: int
    timeTaken: float
    deviceId: str
    ipAddress: str

class UserProfile(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    role: str = "user"

# AI Fraud Detection Model
class FraudDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.is_trained = False
    
    def train_model(self, training_data):
        if len(training_data) > 10:
            self.model.fit(training_data)
            self.is_trained = True
    
    def predict_fraud(self, booking_features):
        if not self.is_trained:
            # Use rule-based detection for initial bookings
            return self._rule_based_detection(booking_features)
        
        features = np.array(booking_features).reshape(1, -1)
        anomaly_score = self.model.decision_function(features)[0]
        is_anomaly = self.model.predict(features)[0] == -1
        
        # Convert to fraud score (0-1)
        fraud_score = max(0, min(1, (0.5 - anomaly_score) * 2))
        
        if fraud_score > 0.8:
            risk_level = "Very High"
        elif fraud_score > 0.6:
            risk_level = "High"
        elif fraud_score > 0.4:
            risk_level = "Medium"
        else:
            risk_level = "Low"
        
        return {"fraudScore": fraud_score, "riskLevel": risk_level}
    
    def _rule_based_detection(self, features):
        tickets_count, time_taken, booking_frequency, qr_scan_count = features
        
        fraud_score = 0.0
        
        # Rule 1: Too many tickets
        if tickets_count > 4:
            fraud_score += 0.3
        
        # Rule 2: Too fast booking
        if time_taken < 5:
            fraud_score += 0.2
        
        # Rule 3: High booking frequency
        if booking_frequency > 5:
            fraud_score += 0.3
        
        # Rule 4: Multiple QR scans
        if qr_scan_count > 1:
            fraud_score += 0.4
        
        fraud_score = min(1.0, fraud_score)
        
        if fraud_score > 0.8:
            risk_level = "Very High"
        elif fraud_score > 0.6:
            risk_level = "High"
        elif fraud_score > 0.4:
            risk_level = "Medium"
        else:
            risk_level = "Low"
        
        return {"fraudScore": fraud_score, "riskLevel": risk_level}

fraud_detector = FraudDetector()

# Authentication helper
async def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        # For development, allow a test token
        if token == "test-token":
            return {"uid": "test-user", "email": "test@example.com"}
        
        decoded_token = auth.verify_id_token(token)
        return decoded_token
    except Exception as e:
        # For development, return a mock user if Firebase is not configured
        if "firebase" in str(e).lower() or "credential" in str(e).lower():
            print(f"⚠️ Firebase auth not configured, using mock user: {e}")
            return {"uid": "mock-user", "email": "mock@example.com"}
        raise HTTPException(status_code=401, detail="Invalid authentication token")

# AI Event Intelligence
def generate_event_intelligence(event_data: EventInput):
    capacity_ratio = event_data.expectedCrowd / event_data.venueCapacity
    
    # Crowd risk assessment
    if capacity_ratio > 0.9:
        crowd_risk = "High"
        max_tickets = 2
    elif capacity_ratio > 0.7:
        crowd_risk = "Medium"
        max_tickets = 3
    else:
        crowd_risk = "Low"
        max_tickets = 5
    
    # Pricing suggestion
    base_price = event_data.baseTicketPrice
    price_range = f"₹{int(base_price * 0.9)}–₹{int(base_price * 1.1)}"
    
    # Agenda suggestion based on event type
    agenda_map = {
        "Conference": ["Registration & Welcome", "Keynote Speech", "Technical Sessions", "Networking Break", "Panel Discussion", "Closing Ceremony"],
        "Concert": ["Sound Check", "Opening Act", "Main Performance", "Encore", "Meet & Greet"],
        "Workshop": ["Introduction", "Hands-on Session 1", "Break", "Hands-on Session 2", "Q&A", "Wrap-up"],
        "Sports": ["Opening Ceremony", "Preliminary Rounds", "Semi-finals", "Finals", "Award Ceremony"],
        "Exhibition": ["Setup & Registration", "Guided Tours", "Interactive Sessions", "Networking", "Closing"]
    }
    
    agenda = agenda_map.get(event_data.eventType, ["Opening", "Main Event", "Closing"])
    
    return {
        "crowdRisk": crowd_risk,
        "suggestedMaxTicketsPerUser": max_tickets,
        "pricingRangeSuggestion": price_range,
        "agendaSuggestion": agenda,
        "capacityUtilization": f"{capacity_ratio * 100:.1f}%"
    }

# QR Code Generator
def generate_qr_code(booking_data):
    qr_data = {
        "bookingId": booking_data["bookingId"],
        "userId": booking_data["userId"],
        "eventId": booking_data["eventId"],
        "timestamp": booking_data["timestamp"],
        "ticketsCount": booking_data["ticketsCount"]
    }
    
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(json.dumps(qr_data))
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    
    qr_base64 = base64.b64encode(buffer.getvalue()).decode()
    return qr_base64

# API Endpoints

@app.get("/")
async def root():
    return {"message": "AI Event Management API is running"}

@app.post("/api/events/create")
async def create_event(event_data: EventInput, user_data: dict = Depends(verify_token)):
    try:
        if db is None:
            raise HTTPException(status_code=503, detail="Database not available")
            
        # Check if user is admin
        user_doc = db.collection('users').document(user_data['uid']).get()
        if not user_doc.exists or user_doc.to_dict().get('role') != 'admin':
            # For development, allow mock users to create events
            if user_data['uid'] in ['test-user', 'mock-user']:
                print("⚠️ Development mode: allowing event creation")
            else:
                raise HTTPException(status_code=403, detail="Admin access required")
        
        # Generate AI intelligence
        ai_intelligence = generate_event_intelligence(event_data)
        
        # Create event document
        event_id = str(uuid.uuid4())
        event_doc = {
            "eventId": event_id,
            "eventName": event_data.eventName,
            "eventType": event_data.eventType,
            "venue": event_data.venue,
            "venueCapacity": event_data.venueCapacity,
            "expectedCrowd": event_data.expectedCrowd,
            "eventDuration": event_data.eventDuration,
            "targetAudience": event_data.targetAudience,
            "preferredTimeSlot": event_data.preferredTimeSlot,
            "baseTicketPrice": event_data.baseTicketPrice,
            "eventDate": event_data.eventDate,
            "eventTime": event_data.eventTime,
            "description": event_data.description,
            "aiIntelligence": ai_intelligence,
            "availableTickets": event_data.venueCapacity,
            "createdBy": user_data['uid'],
            "createdAt": datetime.now().isoformat(),
            "isActive": True
        }
        
        db.collection('events').document(event_id).set(event_doc)
        
        return {
            "success": True,
            "eventId": event_id,
            "aiIntelligence": ai_intelligence
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/events")
async def get_events():
    try:
        if db is None:
            # Return mock events for development
            return {
                "events": [
                    {
                        "eventId": "mock-event-1",
                        "eventName": "Sample Tech Conference",
                        "eventType": "Conference",
                        "venue": "Convention Center",
                        "baseTicketPrice": 1500,
                        "eventDate": "2024-12-15",
                        "eventTime": "09:00",
                        "availableTickets": 500,
                        "aiIntelligence": {
                            "crowdRisk": "Medium",
                            "suggestedMaxTicketsPerUser": 3,
                            "pricingRangeSuggestion": "₹1350–₹1650"
                        }
                    }
                ]
            }
        events_ref = db.collection('events').where('isActive', '==', True)
        events = []
        
        for doc in events_ref.stream():
            event_data = doc.to_dict()
            events.append(event_data)
        
        return {"events": events}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/events/{event_id}")
async def get_event(event_id: str):
    try:
        event_doc = db.collection('events').document(event_id).get()
        
        if not event_doc.exists:
            raise HTTPException(status_code=404, detail="Event not found")
        
        return event_doc.to_dict()
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/bookings/create")
async def create_booking(booking_data: BookingInput, user_data: dict = Depends(verify_token)):
    try:
        user_id = user_data['uid']
        
        # Check event availability
        event_doc = db.collection('events').document(booking_data.eventId).get()
        if not event_doc.exists:
            raise HTTPException(status_code=404, detail="Event not found")
        
        event_info = event_doc.to_dict()
        
        if event_info['availableTickets'] < booking_data.ticketsCount:
            raise HTTPException(status_code=400, detail="Not enough tickets available")
        
        # Get user's booking history for fraud detection
        user_bookings = db.collection('bookings').where('userId', '==', user_id).stream()
        booking_frequency = len(list(user_bookings))
        
        # Prepare features for fraud detection
        features = [
            booking_data.ticketsCount,
            booking_data.timeTaken,
            booking_frequency,
            0  # qr_scan_count (initial)
        ]
        
        # AI Fraud Detection
        fraud_result = fraud_detector.predict_fraud(features)
        
        # Decision logic based on risk level
        if fraud_result["riskLevel"] == "Very High":
            # Log fraud attempt
            fraud_log = {
                "userId": user_id,
                "eventId": booking_data.eventId,
                "fraudScore": fraud_result["fraudScore"],
                "riskLevel": fraud_result["riskLevel"],
                "timestamp": datetime.now().isoformat(),
                "action": "blocked"
            }
            db.collection('fraud_logs').add(fraud_log)
            
            # Block user
            db.collection('users').document(user_id).update({"isBlocked": True})
            raise HTTPException(status_code=403, detail="Booking blocked due to suspicious activity")
        
        elif fraud_result["riskLevel"] == "High":
            # In a real implementation, you would require additional verification
            # For now, we'll log and allow with warning
            fraud_log = {
                "userId": user_id,
                "eventId": booking_data.eventId,
                "fraudScore": fraud_result["fraudScore"],
                "riskLevel": fraud_result["riskLevel"],
                "timestamp": datetime.now().isoformat(),
                "action": "flagged"
            }
            db.collection('fraud_logs').add(fraud_log)
        
        # Create booking
        booking_id = str(uuid.uuid4())
        booking_doc = {
            "bookingId": booking_id,
            "userId": user_id,
            "eventId": booking_data.eventId,
            "ticketsCount": booking_data.ticketsCount,
            "totalAmount": event_info['baseTicketPrice'] * booking_data.ticketsCount,
            "bookingTime": datetime.now().isoformat(),
            "fraudScore": fraud_result["fraudScore"],
            "riskLevel": fraud_result["riskLevel"],
            "deviceId": booking_data.deviceId,
            "ipAddress": booking_data.ipAddress,
            "status": "confirmed",
            "qrScanned": False,
            "scanCount": 0
        }
        
        # Generate QR code
        qr_code = generate_qr_code({
            "bookingId": booking_id,
            "userId": user_id,
            "eventId": booking_data.eventId,
            "timestamp": datetime.now().isoformat(),
            "ticketsCount": booking_data.ticketsCount
        })
        
        booking_doc["qrCode"] = qr_code
        
        # Save booking and update available tickets
        db.collection('bookings').document(booking_id).set(booking_doc)
        db.collection('events').document(booking_data.eventId).update({
            "availableTickets": event_info['availableTickets'] - booking_data.ticketsCount
        })
        
        return {
            "success": True,
            "bookingId": booking_id,
            "qrCode": qr_code,
            "fraudAnalysis": fraud_result
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/bookings/user/{user_id}")
async def get_user_bookings(user_id: str, user_data: dict = Depends(verify_token)):
    try:
        if user_data['uid'] != user_id:
            raise HTTPException(status_code=403, detail="Access denied")
        
        bookings_ref = db.collection('bookings').where('userId', '==', user_id)
        bookings = []
        
        for doc in bookings_ref.stream():
            booking_data = doc.to_dict()
            
            # Get event details
            event_doc = db.collection('events').document(booking_data['eventId']).get()
            if event_doc.exists:
                booking_data['eventDetails'] = event_doc.to_dict()
            
            bookings.append(booking_data)
        
        return {"bookings": bookings}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/qr/validate")
async def validate_qr(qr_data: dict, user_data: dict = Depends(verify_token)):
    try:
        booking_id = qr_data.get("bookingId")
        
        if not booking_id:
            raise HTTPException(status_code=400, detail="Invalid QR code")
        
        # Get booking
        booking_doc = db.collection('bookings').document(booking_id).get()
        
        if not booking_doc.exists:
            raise HTTPException(status_code=404, detail="Booking not found")
        
        booking_info = booking_doc.to_dict()
        
        # Check if already scanned
        if booking_info.get('qrScanned', False):
            # Log duplicate scan attempt
            fraud_log = {
                "userId": booking_info['userId'],
                "bookingId": booking_id,
                "eventId": booking_info['eventId'],
                "fraudScore": 0.9,
                "riskLevel": "High",
                "timestamp": datetime.now().isoformat(),
                "action": "duplicate_qr_scan"
            }
            db.collection('fraud_logs').add(fraud_log)
            
            raise HTTPException(status_code=400, detail="QR code already used")
        
        # Mark as scanned
        db.collection('bookings').document(booking_id).update({
            "qrScanned": True,
            "scanCount": booking_info.get('scanCount', 0) + 1,
            "scanTime": datetime.now().isoformat()
        })
        
        # Log QR scan
        qr_scan_log = {
            "bookingId": booking_id,
            "userId": booking_info['userId'],
            "eventId": booking_info['eventId'],
            "scanTime": datetime.now().isoformat(),
            "scannedBy": user_data['uid']
        }
        db.collection('qr_scans').add(qr_scan_log)
        
        return {
            "success": True,
            "message": "QR code validated successfully",
            "bookingDetails": booking_info
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/admin/dashboard")
async def admin_dashboard(user_data: dict = Depends(verify_token)):
    try:
        # Check if user is admin
        user_doc = db.collection('users').document(user_data['uid']).get()
        if not user_doc.exists or user_doc.to_dict().get('role') != 'admin':
            raise HTTPException(status_code=403, detail="Admin access required")
        
        # Get statistics
        events_count = len(list(db.collection('events').stream()))
        bookings_count = len(list(db.collection('bookings').stream()))
        fraud_logs_count = len(list(db.collection('fraud_logs').stream()))
        
        # Get recent fraud alerts
        fraud_alerts = []
        fraud_logs_ref = db.collection('fraud_logs').order_by('timestamp', direction=firestore.Query.DESCENDING).limit(10)
        
        for doc in fraud_logs_ref.stream():
            fraud_alerts.append(doc.to_dict())
        
        return {
            "statistics": {
                "totalEvents": events_count,
                "totalBookings": bookings_count,
                "fraudAlertsCount": fraud_logs_count
            },
            "recentFraudAlerts": fraud_alerts
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/users/profile")
async def create_user_profile(profile_data: UserProfile, user_data: dict = Depends(verify_token)):
    try:
        user_id = user_data['uid']
        
        # Check if profile already exists
        user_doc = db.collection('users').document(user_id).get()
        
        profile_doc = {
            "userId": user_id,
            "name": profile_data.name,
            "email": profile_data.email,
            "phone": profile_data.phone,
            "role": profile_data.role,
            "loginAttempts": 0,
            "isBlocked": False,
            "createdAt": datetime.now().isoformat()
        }
        
        if user_doc.exists:
            # Update existing profile
            db.collection('users').document(user_id).update(profile_doc)
        else:
            # Create new profile
            db.collection('users').document(user_id).set(profile_doc)
        
        return {"success": True, "message": "Profile updated successfully"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/users/profile/{user_id}")
async def get_user_profile(user_id: str, user_data: dict = Depends(verify_token)):
    try:
        if user_data['uid'] != user_id:
            # Check if requester is admin
            requester_doc = db.collection('users').document(user_data['uid']).get()
            if not requester_doc.exists or requester_doc.to_dict().get('role') != 'admin':
                raise HTTPException(status_code=403, detail="Access denied")
        
        user_doc = db.collection('users').document(user_id).get()
        
        if not user_doc.exists:
            raise HTTPException(status_code=404, detail="User not found")
        
        return user_doc.to_dict()
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)