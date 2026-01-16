from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import numpy as np
from sklearn.ensemble import IsolationForest
import qrcode
import io
import base64
from datetime import datetime, timedelta
import uuid
import json
import os

app = FastAPI(title="AI Event Management API", version="1.0.0")
security = HTTPBearer()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for development
events_db = {}
bookings_db = {}
users_db = {}
fraud_logs_db = {}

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

# AI Fraud Detection
class FraudDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.is_trained = False
    
    def predict_fraud(self, booking_features):
        tickets_count, time_taken, booking_frequency, qr_scan_count = booking_features
        
        fraud_score = 0.0
        
        if tickets_count > 4:
            fraud_score += 0.3
        if time_taken < 5:
            fraud_score += 0.2
        if booking_frequency > 5:
            fraud_score += 0.3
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

# Mock authentication
async def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    if token == "test-token":
        return {"uid": "test-user", "email": "test@example.com"}
    return {"uid": "mock-user", "email": "mock@example.com"}

# AI Event Intelligence
def generate_event_intelligence(event_data: EventInput):
    capacity_ratio = event_data.expectedCrowd / event_data.venueCapacity
    
    if capacity_ratio > 0.9:
        crowd_risk = "High"
        max_tickets = 2
    elif capacity_ratio > 0.7:
        crowd_risk = "Medium"
        max_tickets = 3
    else:
        crowd_risk = "Low"
        max_tickets = 5
    
    base_price = event_data.baseTicketPrice
    price_range = f"₹{int(base_price * 0.9)}–₹{int(base_price * 1.1)}"
    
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
    return {"message": "AI Event Management API is running", "status": "OK"}

@app.post("/api/events/create")
async def create_event(event_data: EventInput, user_data: dict = Depends(verify_token)):
    try:
        # Generate AI intelligence
        ai_intelligence = generate_event_intelligence(event_data)
        
        # Create event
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
        
        events_db[event_id] = event_doc
        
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
        events = [event for event in events_db.values() if event.get('isActive', True)]
        return {"events": events}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/events/{event_id}")
async def get_event(event_id: str):
    try:
        if event_id not in events_db:
            raise HTTPException(status_code=404, detail="Event not found")
        return events_db[event_id]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/bookings/create")
async def create_booking(booking_data: BookingInput, user_data: dict = Depends(verify_token)):
    try:
        user_id = user_data['uid']
        
        # Check event exists
        if booking_data.eventId not in events_db:
            raise HTTPException(status_code=404, detail="Event not found")
        
        event_info = events_db[booking_data.eventId]
        
        if event_info['availableTickets'] < booking_data.ticketsCount:
            raise HTTPException(status_code=400, detail="Not enough tickets available")
        
        # Get user's booking history
        user_bookings = [b for b in bookings_db.values() if b['userId'] == user_id]
        booking_frequency = len(user_bookings)
        
        # AI Fraud Detection
        features = [booking_data.ticketsCount, booking_data.timeTaken, booking_frequency, 0]
        fraud_result = fraud_detector.predict_fraud(features)
        
        if fraud_result["riskLevel"] == "Very High":
            fraud_logs_db[str(uuid.uuid4())] = {
                "userId": user_id,
                "eventId": booking_data.eventId,
                "fraudScore": fraud_result["fraudScore"],
                "riskLevel": fraud_result["riskLevel"],
                "timestamp": datetime.now().isoformat(),
                "action": "blocked"
            }
            raise HTTPException(status_code=403, detail="Booking blocked due to suspicious activity")
        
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
        
        # Save booking and update tickets
        bookings_db[booking_id] = booking_doc
        events_db[booking_data.eventId]['availableTickets'] -= booking_data.ticketsCount
        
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
        
        bookings = []
        for booking in bookings_db.values():
            if booking['userId'] == user_id:
                booking_copy = booking.copy()
                if booking['eventId'] in events_db:
                    booking_copy['eventDetails'] = events_db[booking['eventId']]
                bookings.append(booking_copy)
        
        return {"bookings": bookings}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/qr/validate")
async def validate_qr(qr_data: dict, user_data: dict = Depends(verify_token)):
    try:
        booking_id = qr_data.get("bookingId")
        
        if not booking_id or booking_id not in bookings_db:
            raise HTTPException(status_code=404, detail="Booking not found")
        
        booking_info = bookings_db[booking_id]
        
        if booking_info.get('qrScanned', False):
            raise HTTPException(status_code=400, detail="QR code already used")
        
        # Mark as scanned
        bookings_db[booking_id]['qrScanned'] = True
        bookings_db[booking_id]['scanCount'] = booking_info.get('scanCount', 0) + 1
        bookings_db[booking_id]['scanTime'] = datetime.now().isoformat()
        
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
        events_count = len(events_db)
        bookings_count = len(bookings_db)
        fraud_logs_count = len(fraud_logs_db)
        
        recent_fraud_alerts = list(fraud_logs_db.values())[-10:]
        
        return {
            "statistics": {
                "totalEvents": events_count,
                "totalBookings": bookings_count,
                "fraudAlertsCount": fraud_logs_count
            },
            "recentFraudAlerts": recent_fraud_alerts
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/users/profile")
async def create_user_profile(profile_data: UserProfile, user_data: dict = Depends(verify_token)):
    try:
        user_id = user_data['uid']
        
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
        
        users_db[user_id] = profile_doc
        
        return {"success": True, "message": "Profile updated successfully"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)