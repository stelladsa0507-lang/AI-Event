from datetime import datetime
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field
import uuid

class UserModel(BaseModel):
    userId: str
    name: str
    email: str
    phone: Optional[str] = None
    role: str = "user"
    loginAttempts: int = 0
    isBlocked: bool = False
    createdAt: str = Field(default_factory=lambda: datetime.now().isoformat())
    lastLogin: Optional[str] = None

class EventModel(BaseModel):
    eventId: str = Field(default_factory=lambda: str(uuid.uuid4()))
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
    aiIntelligence: Optional[Dict[str, Any]] = None
    availableTickets: int
    createdBy: str
    createdAt: str = Field(default_factory=lambda: datetime.now().isoformat())
    isActive: bool = True
    imageUrl: Optional[str] = None
    tags: List[str] = []

class BookingModel(BaseModel):
    bookingId: str = Field(default_factory=lambda: str(uuid.uuid4()))
    userId: str
    eventId: str
    ticketsCount: int
    totalAmount: float
    bookingTime: str = Field(default_factory=lambda: datetime.now().isoformat())
    fraudScore: float
    riskLevel: str
    deviceId: str
    ipAddress: str
    status: str = "confirmed"
    qrCode: Optional[str] = None
    qrScanned: bool = False
    scanCount: int = 0
    scanTime: Optional[str] = None
    paymentMethod: Optional[str] = None
    paymentId: Optional[str] = None

class FraudLogModel(BaseModel):
    logId: str = Field(default_factory=lambda: str(uuid.uuid4()))
    userId: str
    eventId: Optional[str] = None
    bookingId: Optional[str] = None
    fraudScore: float
    riskLevel: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
    action: str
    details: Optional[Dict[str, Any]] = None
    ipAddress: Optional[str] = None
    deviceId: Optional[str] = None

class QRScanModel(BaseModel):
    scanId: str = Field(default_factory=lambda: str(uuid.uuid4()))
    bookingId: str
    userId: str
    eventId: str
    scanTime: str = Field(default_factory=lambda: datetime.now().isoformat())
    scannedBy: str
    scanLocation: Optional[str] = None
    isValid: bool = True

class DatabaseManager:
    def __init__(self, firestore_client):
        self.db = firestore_client
    
    # User operations
    async def create_user(self, user_data: UserModel) -> bool:
        try:
            self.db.collection('users').document(user_data.userId).set(user_data.dict())
            return True
        except Exception as e:
            print(f"Error creating user: {e}")
            return False
    
    async def get_user(self, user_id: str) -> Optional[Dict]:
        try:
            doc = self.db.collection('users').document(user_id).get()
            return doc.to_dict() if doc.exists else None
        except Exception as e:
            print(f"Error getting user: {e}")
            return None
    
    async def update_user(self, user_id: str, update_data: Dict) -> bool:
        try:
            self.db.collection('users').document(user_id).update(update_data)
            return True
        except Exception as e:
            print(f"Error updating user: {e}")
            return False
    
    async def block_user(self, user_id: str) -> bool:
        return await self.update_user(user_id, {"isBlocked": True})
    
    async def increment_login_attempts(self, user_id: str) -> bool:
        try:
            user_ref = self.db.collection('users').document(user_id)
            user_doc = user_ref.get()
            
            if user_doc.exists:
                current_attempts = user_doc.to_dict().get('loginAttempts', 0)
                user_ref.update({"loginAttempts": current_attempts + 1})
                
                # Block user after 5 failed attempts
                if current_attempts + 1 >= 5:
                    user_ref.update({"isBlocked": True})
                
                return True
            return False
        except Exception as e:
            print(f"Error incrementing login attempts: {e}")
            return False
    
    # Event operations
    async def create_event(self, event_data: EventModel) -> Optional[str]:
        try:
            event_dict = event_data.dict()
            event_dict['availableTickets'] = event_data.venueCapacity
            self.db.collection('events').document(event_data.eventId).set(event_dict)
            return event_data.eventId
        except Exception as e:
            print(f"Error creating event: {e}")
            return None
    
    async def get_event(self, event_id: str) -> Optional[Dict]:
        try:
            doc = self.db.collection('events').document(event_id).get()
            return doc.to_dict() if doc.exists else None
        except Exception as e:
            print(f"Error getting event: {e}")
            return None
    
    async def get_all_events(self, active_only: bool = True) -> List[Dict]:
        try:
            query = self.db.collection('events')
            if active_only:
                query = query.where('isActive', '==', True)
            
            events = []
            for doc in query.stream():
                events.append(doc.to_dict())
            
            return events
        except Exception as e:
            print(f"Error getting events: {e}")
            return []
    
    async def update_event(self, event_id: str, update_data: Dict) -> bool:
        try:
            self.db.collection('events').document(event_id).update(update_data)
            return True
        except Exception as e:
            print(f"Error updating event: {e}")
            return False
    
    async def update_available_tickets(self, event_id: str, tickets_booked: int) -> bool:
        try:
            event_ref = self.db.collection('events').document(event_id)
            event_doc = event_ref.get()
            
            if event_doc.exists:
                current_available = event_doc.to_dict().get('availableTickets', 0)
                new_available = current_available - tickets_booked
                
                if new_available >= 0:
                    event_ref.update({"availableTickets": new_available})
                    return True
            return False
        except Exception as e:
            print(f"Error updating available tickets: {e}")
            return False
    
    # Booking operations
    async def create_booking(self, booking_data: BookingModel) -> Optional[str]:
        try:
            self.db.collection('bookings').document(booking_data.bookingId).set(booking_data.dict())
            return booking_data.bookingId
        except Exception as e:
            print(f"Error creating booking: {e}")
            return None
    
    async def get_booking(self, booking_id: str) -> Optional[Dict]:
        try:
            doc = self.db.collection('bookings').document(booking_id).get()
            return doc.to_dict() if doc.exists else None
        except Exception as e:
            print(f"Error getting booking: {e}")
            return None
    
    async def get_user_bookings(self, user_id: str) -> List[Dict]:
        try:
            bookings = []
            query = self.db.collection('bookings').where('userId', '==', user_id)
            
            for doc in query.stream():
                booking_data = doc.to_dict()
                
                # Get event details
                event_data = await self.get_event(booking_data['eventId'])
                if event_data:
                    booking_data['eventDetails'] = event_data
                
                bookings.append(booking_data)
            
            return bookings
        except Exception as e:
            print(f"Error getting user bookings: {e}")
            return []
    
    async def update_booking(self, booking_id: str, update_data: Dict) -> bool:
        try:
            self.db.collection('bookings').document(booking_id).update(update_data)
            return True
        except Exception as e:
            print(f"Error updating booking: {e}")
            return False
    
    async def mark_qr_scanned(self, booking_id: str, scanned_by: str) -> bool:
        try:
            booking_ref = self.db.collection('bookings').document(booking_id)
            booking_doc = booking_ref.get()
            
            if booking_doc.exists:
                current_scan_count = booking_doc.to_dict().get('scanCount', 0)
                booking_ref.update({
                    "qrScanned": True,
                    "scanCount": current_scan_count + 1,
                    "scanTime": datetime.now().isoformat()
                })
                return True
            return False
        except Exception as e:
            print(f"Error marking QR as scanned: {e}")
            return False
    
    # Fraud log operations
    async def create_fraud_log(self, fraud_data: FraudLogModel) -> bool:
        try:
            self.db.collection('fraud_logs').document(fraud_data.logId).set(fraud_data.dict())
            return True
        except Exception as e:
            print(f"Error creating fraud log: {e}")
            return False
    
    async def get_fraud_logs(self, limit: int = 50) -> List[Dict]:
        try:
            logs = []
            query = self.db.collection('fraud_logs').order_by('timestamp', direction='DESCENDING').limit(limit)
            
            for doc in query.stream():
                logs.append(doc.to_dict())
            
            return logs
        except Exception as e:
            print(f"Error getting fraud logs: {e}")
            return []
    
    async def get_user_fraud_logs(self, user_id: str) -> List[Dict]:
        try:
            logs = []
            query = self.db.collection('fraud_logs').where('userId', '==', user_id)
            
            for doc in query.stream():
                logs.append(doc.to_dict())
            
            return logs
        except Exception as e:
            print(f"Error getting user fraud logs: {e}")
            return []
    
    # QR scan operations
    async def create_qr_scan_log(self, scan_data: QRScanModel) -> bool:
        try:
            self.db.collection('qr_scans').document(scan_data.scanId).set(scan_data.dict())
            return True
        except Exception as e:
            print(f"Error creating QR scan log: {e}")
            return False
    
    async def get_qr_scans(self, booking_id: str) -> List[Dict]:
        try:
            scans = []
            query = self.db.collection('qr_scans').where('bookingId', '==', booking_id)
            
            for doc in query.stream():
                scans.append(doc.to_dict())
            
            return scans
        except Exception as e:
            print(f"Error getting QR scans: {e}")
            return []
    
    # Analytics and reporting
    async def get_admin_statistics(self) -> Dict[str, Any]:
        try:
            # Count documents in each collection
            events_count = len(list(self.db.collection('events').stream()))
            bookings_count = len(list(self.db.collection('bookings').stream()))
            users_count = len(list(self.db.collection('users').stream()))
            fraud_logs_count = len(list(self.db.collection('fraud_logs').stream()))
            
            # Get recent activity
            recent_bookings = []
            recent_bookings_query = self.db.collection('bookings').order_by('bookingTime', direction='DESCENDING').limit(10)
            
            for doc in recent_bookings_query.stream():
                booking_data = doc.to_dict()
                event_data = await self.get_event(booking_data['eventId'])
                if event_data:
                    booking_data['eventName'] = event_data['eventName']
                recent_bookings.append(booking_data)
            
            # Get high-risk bookings
            high_risk_bookings = []
            high_risk_query = self.db.collection('bookings').where('riskLevel', 'in', ['High', 'Very High']).limit(20)
            
            for doc in high_risk_query.stream():
                high_risk_bookings.append(doc.to_dict())
            
            return {
                "totalEvents": events_count,
                "totalBookings": bookings_count,
                "totalUsers": users_count,
                "fraudAlertsCount": fraud_logs_count,
                "recentBookings": recent_bookings,
                "highRiskBookings": high_risk_bookings
            }
        except Exception as e:
            print(f"Error getting admin statistics: {e}")
            return {}
    
    async def get_event_analytics(self, event_id: str) -> Dict[str, Any]:
        try:
            event_data = await self.get_event(event_id)
            if not event_data:
                return {}
            
            # Get bookings for this event
            bookings_query = self.db.collection('bookings').where('eventId', '==', event_id)
            bookings = list(bookings_query.stream())
            
            total_bookings = len(bookings)
            total_tickets_sold = sum(booking.to_dict().get('ticketsCount', 0) for booking in bookings)
            total_revenue = sum(booking.to_dict().get('totalAmount', 0) for booking in bookings)
            
            # Risk analysis
            risk_distribution = {"Low": 0, "Medium": 0, "High": 0, "Very High": 0}
            for booking in bookings:
                risk_level = booking.to_dict().get('riskLevel', 'Low')
                risk_distribution[risk_level] += 1
            
            return {
                "eventDetails": event_data,
                "totalBookings": total_bookings,
                "totalTicketsSold": total_tickets_sold,
                "totalRevenue": total_revenue,
                "availableTickets": event_data.get('availableTickets', 0),
                "capacityUtilization": f"{(total_tickets_sold / event_data['venueCapacity']) * 100:.1f}%",
                "riskDistribution": risk_distribution
            }
        except Exception as e:
            print(f"Error getting event analytics: {e}")
            return {}

# Utility functions for data validation and transformation
class DataValidator:
    @staticmethod
    def validate_email(email: str) -> bool:
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        import re
        # Indian phone number pattern
        pattern = r'^(\+91|91)?[6-9]\d{9}$'
        return re.match(pattern, phone.replace(' ', '').replace('-', '')) is not None
    
    @staticmethod
    def validate_event_date(event_date: str) -> bool:
        try:
            event_datetime = datetime.fromisoformat(event_date)
            return event_datetime > datetime.now()
        except:
            return False
    
    @staticmethod
    def sanitize_input(input_str: str) -> str:
        # Basic input sanitization
        if not isinstance(input_str, str):
            return str(input_str)
        
        # Remove potentially harmful characters
        import re
        sanitized = re.sub(r'[<>"\']', '', input_str)
        return sanitized.strip()
    
    @staticmethod
    def validate_ticket_count(count: int, max_allowed: int = 5) -> bool:
        return 1 <= count <= max_allowed
    
    @staticmethod
    def validate_price(price: float) -> bool:
        return 0 < price <= 100000  # Max price limit