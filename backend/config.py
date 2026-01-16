import os
from typing import List
from pydantic import BaseSettings

class Settings(BaseSettings):
    # API Configuration
    API_TITLE: str = "AI Event Management API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "AI-powered event management and ticket booking system with fraud detection"
    
    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    RELOAD: bool = True
    
    # Firebase Configuration
    FIREBASE_PROJECT_ID: str = ""
    FIREBASE_PRIVATE_KEY_ID: str = ""
    FIREBASE_PRIVATE_KEY: str = ""
    FIREBASE_CLIENT_EMAIL: str = ""
    FIREBASE_CLIENT_ID: str = ""
    FIREBASE_SERVICE_ACCOUNT_PATH: str = "firebase-service-account.json"
    
    # Security Configuration
    JWT_SECRET_KEY: str = "your-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS Configuration
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ]
    ALLOWED_METHODS: List[str] = ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    ALLOWED_HEADERS: List[str] = ["*"]
    ALLOW_CREDENTIALS: bool = True
    
    # AI/ML Configuration
    FRAUD_MODEL_PATH: str = "fraud_model.pkl"
    FRAUD_THRESHOLD_LOW: float = 0.4
    FRAUD_THRESHOLD_MEDIUM: float = 0.6
    FRAUD_THRESHOLD_HIGH: float = 0.8
    ML_MODEL_RETRAIN_INTERVAL: int = 24  # hours
    
    # Rate Limiting
    MAX_LOGIN_ATTEMPTS: int = 5
    MAX_BOOKINGS_PER_HOUR: int = 10
    MAX_TICKETS_PER_BOOKING: int = 5
    BOOKING_TIME_WINDOW: int = 300  # seconds
    
    # QR Code Configuration
    QR_CODE_SIZE: int = 10
    QR_CODE_BORDER: int = 5
    QR_CODE_FORMAT: str = "PNG"
    
    # Event Configuration
    MAX_EVENT_CAPACITY: int = 100000
    MIN_EVENT_PRICE: float = 1.0
    MAX_EVENT_PRICE: float = 100000.0
    EVENT_CREATION_COOLDOWN: int = 60  # seconds
    
    # Database Configuration
    DB_CONNECTION_TIMEOUT: int = 30
    DB_MAX_RETRIES: int = 3
    DB_BATCH_SIZE: int = 500
    
    # Logging Configuration
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_FILE: str = "app.log"
    LOG_MAX_SIZE: int = 10485760  # 10MB
    LOG_BACKUP_COUNT: int = 5
    
    # Email Configuration (for notifications)
    SMTP_SERVER: str = ""
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM: str = ""
    
    # Monitoring and Analytics
    ENABLE_METRICS: bool = True
    METRICS_ENDPOINT: str = "/metrics"
    HEALTH_CHECK_ENDPOINT: str = "/health"
    
    # Cache Configuration
    CACHE_TTL: int = 3600  # 1 hour
    CACHE_MAX_SIZE: int = 1000
    
    # File Upload Configuration
    MAX_FILE_SIZE: int = 5242880  # 5MB
    ALLOWED_FILE_TYPES: List[str] = ["jpg", "jpeg", "png", "pdf"]
    UPLOAD_DIRECTORY: str = "uploads"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Create settings instance
settings = Settings()

# Environment-specific configurations
class DevelopmentSettings(Settings):
    DEBUG: bool = True
    RELOAD: bool = True
    LOG_LEVEL: str = "DEBUG"

class ProductionSettings(Settings):
    DEBUG: bool = False
    RELOAD: bool = False
    LOG_LEVEL: str = "WARNING"
    ALLOWED_ORIGINS: List[str] = [
        "https://yourdomain.com",
        "https://www.yourdomain.com"
    ]

class TestingSettings(Settings):
    DEBUG: bool = True
    FIREBASE_PROJECT_ID: str = "test-project"
    DB_CONNECTION_TIMEOUT: int = 5

def get_settings() -> Settings:
    """Get settings based on environment"""
    env = os.getenv("ENVIRONMENT", "development").lower()
    
    if env == "production":
        return ProductionSettings()
    elif env == "testing":
        return TestingSettings()
    else:
        return DevelopmentSettings()

# AI Model Configuration
class AIModelConfig:
    # Fraud Detection Model Parameters
    ISOLATION_FOREST_CONTAMINATION = 0.1
    ISOLATION_FOREST_N_ESTIMATORS = 100
    ISOLATION_FOREST_RANDOM_STATE = 42
    
    # Feature Engineering
    FEATURE_NAMES = [
        'tickets_count',
        'time_taken',
        'booking_frequency',
        'qr_scan_count',
        'hour_of_day',
        'day_of_week',
        'price_per_ticket',
        'user_age_days'
    ]
    
    # Event Intelligence Parameters
    EVENT_TYPE_MULTIPLIERS = {
        "Conference": 1.2,
        "Concert": 1.5,
        "Workshop": 0.8,
        "Sports": 1.3,
        "Exhibition": 1.0
    }
    
    AUDIENCE_MULTIPLIERS = {
        "Students": 0.8,
        "Professionals": 1.2,
        "General": 1.0,
        "VIP": 1.8
    }
    
    # Risk Assessment Thresholds
    CAPACITY_RISK_THRESHOLDS = {
        "low": 0.7,
        "medium": 0.85,
        "high": 0.95
    }

# Database Collection Names
class Collections:
    USERS = "users"
    EVENTS = "events"
    BOOKINGS = "bookings"
    FRAUD_LOGS = "fraud_logs"
    QR_SCANS = "qr_scans"
    ANALYTICS = "analytics"
    NOTIFICATIONS = "notifications"

# API Response Messages
class Messages:
    # Success Messages
    SUCCESS_EVENT_CREATED = "Event created successfully"
    SUCCESS_BOOKING_CREATED = "Booking created successfully"
    SUCCESS_QR_VALIDATED = "QR code validated successfully"
    SUCCESS_PROFILE_UPDATED = "Profile updated successfully"
    
    # Error Messages
    ERROR_INVALID_TOKEN = "Invalid authentication token"
    ERROR_ACCESS_DENIED = "Access denied"
    ERROR_EVENT_NOT_FOUND = "Event not found"
    ERROR_BOOKING_NOT_FOUND = "Booking not found"
    ERROR_USER_NOT_FOUND = "User not found"
    ERROR_INSUFFICIENT_TICKETS = "Not enough tickets available"
    ERROR_BOOKING_BLOCKED = "Booking blocked due to suspicious activity"
    ERROR_QR_ALREADY_USED = "QR code already used"
    ERROR_INVALID_QR = "Invalid QR code"
    ERROR_USER_BLOCKED = "User account is blocked"
    ERROR_INVALID_INPUT = "Invalid input data"
    ERROR_RATE_LIMIT = "Rate limit exceeded"
    
    # Warning Messages
    WARNING_HIGH_FRAUD_RISK = "High fraud risk detected"
    WARNING_CAPACITY_EXCEEDED = "Event capacity nearly exceeded"
    WARNING_DUPLICATE_BOOKING = "Duplicate booking attempt detected"

# HTTP Status Codes
class StatusCodes:
    OK = 200
    CREATED = 201
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    CONFLICT = 409
    TOO_MANY_REQUESTS = 429
    INTERNAL_SERVER_ERROR = 500

# Validation Rules
class ValidationRules:
    # User Validation
    MIN_NAME_LENGTH = 2
    MAX_NAME_LENGTH = 100
    MIN_PASSWORD_LENGTH = 8
    
    # Event Validation
    MIN_EVENT_NAME_LENGTH = 5
    MAX_EVENT_NAME_LENGTH = 200
    MIN_VENUE_CAPACITY = 10
    MAX_VENUE_CAPACITY = 100000
    
    # Booking Validation
    MIN_TICKETS_PER_BOOKING = 1
    MAX_TICKETS_PER_BOOKING = 5
    MIN_BOOKING_TIME = 2.0  # seconds
    
    # Price Validation
    MIN_TICKET_PRICE = 1.0
    MAX_TICKET_PRICE = 100000.0

# Export commonly used configurations
__all__ = [
    "settings",
    "get_settings",
    "AIModelConfig",
    "Collections",
    "Messages",
    "StatusCodes",
    "ValidationRules"
]