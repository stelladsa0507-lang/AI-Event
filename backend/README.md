# AI Event Management Backend

A comprehensive FastAPI-based backend for AI-powered event management and ticket booking system with fraud detection capabilities.

## 🚀 Features

- **AI-Assisted Event Planning**: Intelligent event creation with crowd risk analysis and pricing suggestions
- **Advanced Fraud Detection**: ML-based anomaly detection using Isolation Forest algorithm
- **QR Code Ticket System**: Secure ticket generation and validation
- **Real-time Analytics**: Admin dashboard with comprehensive event and booking analytics
- **Firebase Integration**: Authentication and Firestore database
- **Security**: Role-based access control and input validation

## 📋 Prerequisites

- Python 3.8 or higher
- Firebase project with Firestore enabled
- Firebase service account credentials

## 🛠️ Installation & Setup

### 1. Clone and Navigate
```bash
cd backend
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Firebase Configuration

#### Create Firebase Service Account:
1. Go to Firebase Console → Project Settings → Service Accounts
2. Click "Generate New Private Key"
3. Save the JSON file as `firebase-service-account.json` in the backend directory

#### Set up Firestore Database:
1. Enable Firestore in Firebase Console
2. Deploy the security rules from `firestore.rules`

### 5. Environment Configuration
```bash
# Copy template and configure
copy .env.template .env
# Edit .env with your configuration
```

### 6. Start the Server

#### Option 1: Using the startup script (Windows)
```bash
start_server.bat
```

#### Option 2: Manual start
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at: `http://localhost:8000`

## 📚 API Documentation

### Authentication
All protected endpoints require Firebase ID token in Authorization header:
```
Authorization: Bearer <firebase_id_token>
```

### Core Endpoints

#### Events
- `POST /api/events/create` - Create new event (Admin only)
- `GET /api/events` - Get all active events
- `GET /api/events/{event_id}` - Get specific event details

#### Bookings
- `POST /api/bookings/create` - Create new booking with fraud detection
- `GET /api/bookings/user/{user_id}` - Get user's bookings

#### QR Code Validation
- `POST /api/qr/validate` - Validate QR code and mark as scanned

#### User Management
- `POST /api/users/profile` - Create/update user profile
- `GET /api/users/profile/{user_id}` - Get user profile

#### Admin Dashboard
- `GET /api/admin/dashboard` - Get admin statistics and fraud alerts

### API Documentation
Visit `http://localhost:8000/docs` for interactive Swagger documentation.

## 🤖 AI Features

### 1. Event Intelligence
When creating an event, the AI analyzes:
- Crowd risk assessment based on capacity ratio
- Dynamic pricing suggestions
- Optimal agenda generation
- Revenue projections
- Risk mitigation strategies

### 2. Fraud Detection
The system uses multiple layers of fraud detection:

#### Rule-Based Detection (Initial)
- Suspicious ticket quantities
- Rapid booking patterns
- Multiple QR scan attempts
- Temporal anomalies

#### ML-Based Detection (Advanced)
- Isolation Forest algorithm
- Feature extraction from booking behavior
- Continuous learning from fraud patterns

#### Risk Levels & Actions
- **Low**: Allow booking
- **Medium**: Additional verification (future implementation)
- **High**: Flag for review
- **Very High**: Block booking and user

## 🗄️ Database Schema

### Collections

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
  "aiIntelligence": "object",
  "availableTickets": "number",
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
  "status": "string"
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
  "action": "string",
  "timestamp": "string"
}
```

## 🔒 Security Features

### Firebase Security Rules
- Role-based access control
- User data isolation
- Admin-only operations protection

### Input Validation
- Email and phone number validation
- Event date validation
- Price and ticket count limits
- Input sanitization

### Rate Limiting
- Login attempt tracking
- User blocking after failed attempts
- Booking frequency monitoring

## 🧪 Testing

### Manual Testing
1. Start the server
2. Visit `http://localhost:8000/docs`
3. Test endpoints using the interactive documentation

### Test Event Creation
```json
{
  "eventName": "Tech Conference 2024",
  "eventType": "Conference",
  "venue": "Convention Center",
  "venueCapacity": 1000,
  "expectedCrowd": 800,
  "eventDuration": "8 hours",
  "targetAudience": "Professionals",
  "preferredTimeSlot": "Morning",
  "baseTicketPrice": 1500,
  "eventDate": "2024-12-15",
  "eventTime": "09:00",
  "description": "Annual technology conference"
}
```

## 🚨 Troubleshooting

### Common Issues

#### Firebase Connection Error
- Verify `firebase-service-account.json` is correctly configured
- Check Firebase project permissions
- Ensure Firestore is enabled

#### Import Errors
- Activate virtual environment: `venv\Scripts\activate`
- Install dependencies: `pip install -r requirements.txt`

#### Port Already in Use
- Change port in startup command: `--port 8001`
- Kill existing process using port 8000

### Logs and Debugging
- Enable debug mode in `.env`: `DEBUG=True`
- Check console output for detailed error messages
- Use FastAPI's automatic error responses

## 📈 Performance Optimization

### Database Optimization
- Indexed queries on frequently accessed fields
- Batch operations for bulk updates
- Connection pooling for high traffic

### ML Model Optimization
- Model persistence with pickle
- Feature caching for repeated predictions
- Incremental learning for fraud detection

## 🔄 Deployment

### Production Considerations
1. Use production WSGI server (Gunicorn)
2. Set up proper logging
3. Configure environment variables
4. Enable HTTPS
5. Set up monitoring and alerts

### Docker Deployment (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes with proper testing
4. Submit pull request with detailed description

## 📄 License

This project is licensed under the MIT License.

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review API documentation at `/docs`
3. Check Firebase console for database issues
4. Verify all configuration files are properly set up