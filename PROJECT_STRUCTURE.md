# AI Event Management System - Complete Project Structure

## 📁 Project Overview

```
AI-Event/
├── event-ai-hub/                    # React Frontend
│   ├── src/
│   │   ├── components/              # React components
│   │   ├── pages/                   # Page components
│   │   ├── contexts/                # React contexts
│   │   └── ...
│   └── package.json
│
└── backend/                         # Python FastAPI Backend
    ├── main.py                      # Main FastAPI application
    ├── ai_service.py                # AI/ML services
    ├── database.py                  # Database models & operations
    ├── config.py                    # Configuration settings
    ├── requirements.txt             # Python dependencies
    ├── setup.bat                    # Setup script
    ├── start_server.bat             # Server startup script
    ├── test_api.py                  # API testing suite
    ├── README.md                    # Documentation
    ├── firestore.rules              # Firebase security rules
    ├── .env.template                # Environment variables template
    ├── firebase-service-account.json.template  # Firebase config template
    └── [Generated Files]
        ├── .env                     # Your environment config
        ├── firebase-service-account.json  # Your Firebase credentials
        ├── fraud_model.pkl          # Trained ML model
        └── logs/                    # Application logs
```

## 🚀 Quick Start Guide

### 1. Backend Setup (Required First)

```bash
cd backend
setup.bat                           # Run setup script
```

### 2. Configure Firebase

1. Create Firebase project at https://console.firebase.google.com
2. Enable Authentication and Firestore
3. Generate service account key
4. Save as `firebase-service-account.json`

### 3. Configure Environment

Edit `.env` file with your settings:
```env
FIREBASE_PROJECT_ID=your-project-id
# ... other configurations
```

### 4. Start Backend Server

```bash
start_server.bat                     # Starts on http://localhost:8000
```

### 5. Frontend Setup

```bash
cd event-ai-hub
npm install
npm run dev                          # Starts on http://localhost:5173
```

## 🔧 Backend Components

### Core Files

| File | Purpose | Key Features |
|------|---------|--------------|
| `main.py` | FastAPI application | All API endpoints, authentication, CORS |
| `ai_service.py` | AI/ML services | Fraud detection, event intelligence |
| `database.py` | Database operations | Firestore models, CRUD operations |
| `config.py` | Configuration | Settings, validation rules, constants |

### API Endpoints

#### Authentication & Users
- `POST /api/users/profile` - Create/update user profile
- `GET /api/users/profile/{user_id}` - Get user profile

#### Events (AI-Assisted)
- `POST /api/events/create` - Create event with AI intelligence
- `GET /api/events` - Get all events
- `GET /api/events/{event_id}` - Get specific event

#### Bookings (Fraud Detection)
- `POST /api/bookings/create` - Create booking with fraud analysis
- `GET /api/bookings/user/{user_id}` - Get user bookings

#### QR Code System
- `POST /api/qr/validate` - Validate and scan QR code

#### Admin Dashboard
- `GET /api/admin/dashboard` - Admin statistics and fraud alerts

## 🤖 AI Features Implementation

### 1. Event Intelligence Engine

**Location**: `ai_service.py` → `EventIntelligenceEngine`

**Features**:
- Crowd risk assessment based on capacity ratio
- Dynamic pricing suggestions by event type and audience
- Optimized agenda generation
- Revenue projections (conservative, realistic, optimistic)
- Comprehensive risk assessment

**Example Output**:
```json
{
  "crowdAnalysis": {
    "riskLevel": "Medium",
    "capacityUtilization": "80.0%",
    "suggestedMaxTicketsPerUser": 3
  },
  "pricingStrategy": {
    "optimalPrice": 1200,
    "priceRange": "₹960–₹1560",
    "pricingTiers": [...]
  },
  "agendaOptimization": {
    "suggestedAgenda": [...],
    "timeSlotOptimization": {...}
  }
}
```

### 2. Advanced Fraud Detection

**Location**: `ai_service.py` → `AdvancedFraudDetector`

**Two-Layer Approach**:

#### Layer 1: Rule-Based Detection (Immediate)
- Suspicious ticket quantities (>4 tickets)
- Rapid booking patterns (<5 seconds)
- High booking frequency (>10 bookings)
- Multiple QR scan attempts
- Temporal anomalies (late night bookings)
- New account risks (<1 day old)

#### Layer 2: ML-Based Detection (Advanced)
- **Algorithm**: Isolation Forest
- **Features**: 8 behavioral features
- **Training**: Continuous learning from booking patterns
- **Output**: Fraud score (0-1) and risk level

**Risk Actions**:
- **Low (0-0.4)**: Allow booking
- **Medium (0.4-0.6)**: Additional verification
- **High (0.6-0.8)**: Flag for review
- **Very High (0.8-1.0)**: Block booking + user

### 3. QR Code Security System

**Features**:
- Unique QR codes with booking metadata
- One-time scan validation
- Duplicate scan fraud detection
- Tamper-resistant encoding

## 🗄️ Database Schema (Firestore)

### Collections Structure

#### users
```json
{
  "userId": "string",
  "name": "string", 
  "email": "string",
  "phone": "string",
  "role": "user|admin",
  "loginAttempts": "number",
  "isBlocked": "boolean",
  "createdAt": "timestamp"
}
```

#### events
```json
{
  "eventId": "string",
  "eventName": "string",
  "eventType": "Conference|Concert|Workshop|Sports|Exhibition",
  "venue": "string",
  "venueCapacity": "number",
  "expectedCrowd": "number",
  "eventDate": "string",
  "eventTime": "string", 
  "baseTicketPrice": "number",
  "aiIntelligence": {
    "crowdRisk": "string",
    "suggestedMaxTicketsPerUser": "number",
    "pricingRangeSuggestion": "string",
    "agendaSuggestion": ["array"]
  },
  "availableTickets": "number",
  "createdBy": "string",
  "isActive": "boolean"
}
```

#### bookings
```json
{
  "bookingId": "string",
  "userId": "string",
  "eventId": "string", 
  "ticketsCount": "number",
  "totalAmount": "number",
  "fraudScore": "number",
  "riskLevel": "string",
  "qrCode": "string",
  "qrScanned": "boolean",
  "scanCount": "number",
  "deviceId": "string",
  "ipAddress": "string",
  "status": "confirmed|cancelled"
}
```

#### fraud_logs
```json
{
  "logId": "string",
  "userId": "string",
  "eventId": "string",
  "fraudScore": "number", 
  "riskLevel": "string",
  "action": "blocked|flagged|allowed",
  "timestamp": "string",
  "details": "object"
}
```

## 🔒 Security Implementation

### Firebase Security Rules
**File**: `firestore.rules`

- Role-based access control
- User data isolation  
- Admin-only operations
- Collection-level permissions

### Input Validation
**File**: `database.py` → `DataValidator`

- Email format validation
- Phone number validation (Indian format)
- Event date validation (future dates only)
- Price and ticket count limits
- Input sanitization

### Authentication Flow
1. Frontend: Firebase Auth (Email/Password)
2. Backend: Firebase ID token verification
3. Database: User role checking
4. API: Protected route access

## 🧪 Testing & Validation

### API Testing Suite
**File**: `test_api.py`

**Test Coverage**:
- Health check
- User profile management
- AI-assisted event creation
- Booking with fraud detection
- QR code validation
- Admin dashboard
- Fraud detection scenarios
- AI intelligence testing

**Run Tests**:
```bash
python test_api.py
```

### Manual Testing
1. Start backend: `start_server.bat`
2. Visit: `http://localhost:8000/docs`
3. Use interactive Swagger documentation

## 📊 Monitoring & Analytics

### Admin Dashboard Features
- Total events, bookings, users count
- Fraud alerts and high-risk bookings
- Recent booking activity
- Event-specific analytics
- Revenue tracking

### Fraud Monitoring
- Real-time fraud score tracking
- Risk level distribution
- Blocked user management
- Suspicious activity alerts

## 🚀 Deployment Considerations

### Production Checklist
- [ ] Update `.env` with production values
- [ ] Use production Firebase project
- [ ] Enable HTTPS
- [ ] Set up proper logging
- [ ] Configure monitoring
- [ ] Use production WSGI server (Gunicorn)
- [ ] Set up backup strategies

### Environment Variables
```env
ENVIRONMENT=production
DEBUG=False
ALLOWED_ORIGINS=https://yourdomain.com
# ... other production settings
```

## 🎯 Key Differentiators

### vs. Movie Booking Systems
1. **Event Types**: Conferences, concerts, workshops, sports, exhibitions
2. **AI Event Planning**: Intelligent event creation assistance
3. **Dynamic Pricing**: Event-type and audience-based pricing
4. **Agenda Optimization**: AI-generated event schedules
5. **Crowd Management**: Capacity-based risk assessment

### Academic Value
1. **Real-world Problem**: Event management fraud detection
2. **AI Integration**: Multiple AI services (fraud detection, event intelligence)
3. **Scalable Architecture**: Microservices-ready design
4. **Security Focus**: Comprehensive security implementation
5. **Industry Standards**: Production-ready code quality

## 📞 Support & Troubleshooting

### Common Issues
1. **Firebase Connection**: Check service account file and project ID
2. **Import Errors**: Ensure virtual environment is activated
3. **Port Conflicts**: Change port in startup script
4. **Authentication**: Verify Firebase ID token format

### Getting Help
1. Check `README.md` for detailed setup instructions
2. Review API documentation at `/docs`
3. Run test suite to validate setup
4. Check logs in `logs/` directory

---

**🎉 You now have a complete, production-ready AI Event Management Backend!**

The system implements all required features:
- ✅ AI-assisted event planning
- ✅ Advanced fraud detection
- ✅ QR code ticket system
- ✅ Firebase integration
- ✅ Admin dashboard
- ✅ Comprehensive security
- ✅ Real-world event types (NOT movies)

Ready to run and integrate with your React frontend!