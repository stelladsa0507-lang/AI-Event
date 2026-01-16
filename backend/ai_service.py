import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from datetime import datetime, timedelta
import json
import pickle
import os

class AdvancedFraudDetector:
    def __init__(self):
        self.isolation_forest = IsolationForest(
            contamination=0.1,
            random_state=42,
            n_estimators=100
        )
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_names = [
            'tickets_count',
            'time_taken',
            'booking_frequency',
            'qr_scan_count',
            'hour_of_day',
            'day_of_week',
            'price_per_ticket',
            'user_age_days'
        ]
    
    def extract_features(self, booking_data, user_history=None):
        """Extract features from booking data for fraud detection"""
        features = []
        
        # Basic booking features
        features.append(booking_data.get('tickets_count', 1))
        features.append(booking_data.get('time_taken', 30))
        features.append(len(user_history) if user_history else 0)
        features.append(booking_data.get('qr_scan_count', 0))
        
        # Temporal features
        booking_time = datetime.fromisoformat(booking_data.get('booking_time', datetime.now().isoformat()))
        features.append(booking_time.hour)
        features.append(booking_time.weekday())
        
        # Price features
        features.append(booking_data.get('price_per_ticket', 500))
        
        # User account age (in days)
        user_created = datetime.fromisoformat(booking_data.get('user_created', datetime.now().isoformat()))
        account_age = (datetime.now() - user_created).days
        features.append(account_age)
        
        return np.array(features)
    
    def train_model(self, training_data):
        """Train the fraud detection model with historical data"""
        if len(training_data) < 50:
            print("Insufficient training data. Using rule-based detection.")
            return False
        
        try:
            # Convert to DataFrame for easier manipulation
            df = pd.DataFrame(training_data, columns=self.feature_names)
            
            # Scale features
            X_scaled = self.scaler.fit_transform(df)
            
            # Train isolation forest
            self.isolation_forest.fit(X_scaled)
            self.is_trained = True
            
            # Save model
            self.save_model()
            
            print(f"Model trained successfully with {len(training_data)} samples")
            return True
            
        except Exception as e:
            print(f"Error training model: {e}")
            return False
    
    def predict_fraud(self, booking_data, user_history=None):
        """Predict fraud probability for a booking"""
        features = self.extract_features(booking_data, user_history)
        
        if not self.is_trained:
            return self._rule_based_detection(features)
        
        try:
            # Scale features
            features_scaled = self.scaler.transform(features.reshape(1, -1))
            
            # Get anomaly score
            anomaly_score = self.isolation_forest.decision_function(features_scaled)[0]
            is_anomaly = self.isolation_forest.predict(features_scaled)[0] == -1
            
            # Convert to fraud score (0-1)
            fraud_score = max(0, min(1, (0.5 - anomaly_score) * 2))
            
            # Determine risk level
            risk_level = self._get_risk_level(fraud_score)
            
            return {
                "fraudScore": round(fraud_score, 3),
                "riskLevel": risk_level,
                "isAnomaly": is_anomaly,
                "features": dict(zip(self.feature_names, features))
            }
            
        except Exception as e:
            print(f"Error in fraud prediction: {e}")
            return self._rule_based_detection(features)
    
    def _rule_based_detection(self, features):
        """Fallback rule-based fraud detection"""
        tickets_count, time_taken, booking_frequency, qr_scan_count, hour, day, price, age = features
        
        fraud_score = 0.0
        
        # Rule 1: Suspicious ticket count
        if tickets_count > 4:
            fraud_score += 0.3
        elif tickets_count == 1 and booking_frequency > 10:
            fraud_score += 0.2
        
        # Rule 2: Booking speed
        if time_taken < 5:
            fraud_score += 0.25
        elif time_taken < 2:
            fraud_score += 0.4
        
        # Rule 3: Booking frequency
        if booking_frequency > 10:
            fraud_score += 0.3
        elif booking_frequency > 5:
            fraud_score += 0.15
        
        # Rule 4: QR scan anomalies
        if qr_scan_count > 1:
            fraud_score += 0.4
        
        # Rule 5: Temporal anomalies
        if hour < 6 or hour > 23:  # Late night bookings
            fraud_score += 0.1
        
        # Rule 6: New account risk
        if age < 1:  # Account created today
            fraud_score += 0.2
        
        # Rule 7: High-value transactions
        if price > 2000 and tickets_count > 3:
            fraud_score += 0.15
        
        fraud_score = min(1.0, fraud_score)
        risk_level = self._get_risk_level(fraud_score)
        
        return {
            "fraudScore": round(fraud_score, 3),
            "riskLevel": risk_level,
            "isAnomaly": fraud_score > 0.5,
            "features": dict(zip(self.feature_names, features))
        }
    
    def _get_risk_level(self, fraud_score):
        """Convert fraud score to risk level"""
        if fraud_score > 0.8:
            return "Very High"
        elif fraud_score > 0.6:
            return "High"
        elif fraud_score > 0.4:
            return "Medium"
        else:
            return "Low"
    
    def save_model(self):
        """Save trained model to disk"""
        try:
            model_data = {
                'isolation_forest': self.isolation_forest,
                'scaler': self.scaler,
                'is_trained': self.is_trained,
                'feature_names': self.feature_names
            }
            
            with open('fraud_model.pkl', 'wb') as f:
                pickle.dump(model_data, f)
                
        except Exception as e:
            print(f"Error saving model: {e}")
    
    def load_model(self):
        """Load trained model from disk"""
        try:
            if os.path.exists('fraud_model.pkl'):
                with open('fraud_model.pkl', 'rb') as f:
                    model_data = pickle.load(f)
                
                self.isolation_forest = model_data['isolation_forest']
                self.scaler = model_data['scaler']
                self.is_trained = model_data['is_trained']
                self.feature_names = model_data['feature_names']
                
                print("Model loaded successfully")
                return True
                
        except Exception as e:
            print(f"Error loading model: {e}")
        
        return False

class EventIntelligenceEngine:
    def __init__(self):
        self.event_type_multipliers = {
            "Conference": 1.2,
            "Concert": 1.5,
            "Workshop": 0.8,
            "Sports": 1.3,
            "Exhibition": 1.0
        }
        
        self.audience_multipliers = {
            "Students": 0.8,
            "Professionals": 1.2,
            "General": 1.0,
            "VIP": 1.8
        }
    
    def generate_comprehensive_intelligence(self, event_data):
        """Generate comprehensive AI intelligence for event planning"""
        
        # Basic calculations
        capacity_ratio = event_data['expectedCrowd'] / event_data['venueCapacity']
        base_price = event_data['baseTicketPrice']
        
        # Advanced crowd risk assessment
        crowd_analysis = self._analyze_crowd_risk(event_data, capacity_ratio)
        
        # Dynamic pricing suggestions
        pricing_analysis = self._generate_pricing_strategy(event_data, base_price)
        
        # Event agenda optimization
        agenda_analysis = self._optimize_event_agenda(event_data)
        
        # Revenue projections
        revenue_analysis = self._project_revenue(event_data, pricing_analysis)
        
        # Risk assessment
        risk_analysis = self._assess_event_risks(event_data, capacity_ratio)
        
        return {
            "crowdAnalysis": crowd_analysis,
            "pricingStrategy": pricing_analysis,
            "agendaOptimization": agenda_analysis,
            "revenueProjection": revenue_analysis,
            "riskAssessment": risk_analysis,
            "recommendations": self._generate_recommendations(event_data, crowd_analysis, risk_analysis)
        }
    
    def _analyze_crowd_risk(self, event_data, capacity_ratio):
        """Analyze crowd-related risks and suggest mitigation strategies"""
        
        # Base risk calculation
        if capacity_ratio > 0.95:
            risk_level = "Very High"
            max_tickets = 1
            crowd_control = "Strict entry control, additional security"
        elif capacity_ratio > 0.85:
            risk_level = "High"
            max_tickets = 2
            crowd_control = "Enhanced security, crowd monitoring"
        elif capacity_ratio > 0.7:
            risk_level = "Medium"
            max_tickets = 3
            crowd_control = "Standard security protocols"
        else:
            risk_level = "Low"
            max_tickets = 5
            crowd_control = "Basic security measures"
        
        # Event type adjustments
        event_type = event_data['eventType']
        if event_type == "Concert":
            max_tickets = max(1, max_tickets - 1)
        elif event_type == "Conference":
            max_tickets = min(5, max_tickets + 1)
        
        return {
            "riskLevel": risk_level,
            "capacityUtilization": f"{capacity_ratio * 100:.1f}%",
            "suggestedMaxTicketsPerUser": max_tickets,
            "crowdControlMeasures": crowd_control,
            "expectedWaitTime": self._calculate_wait_time(capacity_ratio, event_type)
        }
    
    def _generate_pricing_strategy(self, event_data, base_price):
        """Generate dynamic pricing strategy"""
        
        event_type = event_data['eventType']
        target_audience = event_data['targetAudience']
        
        # Apply multipliers
        type_multiplier = self.event_type_multipliers.get(event_type, 1.0)
        audience_multiplier = self.audience_multipliers.get(target_audience, 1.0)
        
        # Calculate price range
        min_price = int(base_price * 0.8 * audience_multiplier)
        max_price = int(base_price * 1.3 * type_multiplier)
        optimal_price = int(base_price * type_multiplier * audience_multiplier)
        
        # Early bird and surge pricing
        early_bird_price = int(optimal_price * 0.85)
        surge_price = int(optimal_price * 1.25)
        
        return {
            "basePrice": base_price,
            "optimalPrice": optimal_price,
            "priceRange": f"₹{min_price}–₹{max_price}",
            "earlyBirdPrice": early_bird_price,
            "surgePrice": surge_price,
            "pricingTiers": [
                {"tier": "Early Bird", "price": early_bird_price, "availability": "First 20%"},
                {"tier": "Regular", "price": optimal_price, "availability": "Next 60%"},
                {"tier": "Last Minute", "price": surge_price, "availability": "Final 20%"}
            ]
        }
    
    def _optimize_event_agenda(self, event_data):
        """Generate optimized event agenda based on type and duration"""
        
        event_type = event_data['eventType']
        duration = event_data['eventDuration']
        time_slot = event_data['preferredTimeSlot']
        
        # Parse duration (assuming format like "6 hours", "2 days")
        duration_hours = self._parse_duration(duration)
        
        agenda_templates = {
            "Conference": {
                "short": ["Registration", "Opening Keynote", "Technical Sessions", "Networking", "Closing"],
                "long": ["Registration & Welcome", "Opening Keynote", "Technical Session 1", "Coffee Break", 
                        "Technical Session 2", "Lunch Break", "Panel Discussion", "Workshop", "Networking", "Closing Ceremony"]
            },
            "Concert": {
                "short": ["Sound Check", "Opening Act", "Main Performance", "Encore"],
                "long": ["Venue Setup", "Sound Check", "Opening Act 1", "Opening Act 2", "Intermission", 
                        "Main Performance", "Encore", "Meet & Greet"]
            },
            "Workshop": {
                "short": ["Introduction", "Hands-on Session", "Q&A", "Wrap-up"],
                "long": ["Welcome & Introductions", "Theory Session", "Hands-on Session 1", "Break", 
                        "Hands-on Session 2", "Project Work", "Presentations", "Q&A", "Certification"]
            },
            "Sports": {
                "short": ["Opening Ceremony", "Preliminary Rounds", "Finals", "Award Ceremony"],
                "long": ["Registration", "Opening Ceremony", "Preliminary Rounds", "Quarter Finals", 
                        "Semi Finals", "Break", "Finals", "Award Ceremony", "Closing"]
            },
            "Exhibition": {
                "short": ["Setup", "Guided Tours", "Interactive Sessions", "Networking"],
                "long": ["Setup & Registration", "Welcome Address", "Guided Tours", "Interactive Sessions", 
                        "Product Demos", "Networking Lunch", "Panel Discussion", "Closing"]
            }
        }
        
        template_key = "long" if duration_hours > 4 else "short"
        agenda = agenda_templates.get(event_type, agenda_templates["Conference"])[template_key]
        
        return {
            "suggestedAgenda": agenda,
            "estimatedDuration": duration,
            "timeSlotOptimization": self._optimize_time_slots(time_slot, duration_hours),
            "breakRecommendations": self._suggest_breaks(duration_hours)
        }
    
    def _project_revenue(self, event_data, pricing_analysis):
        """Project potential revenue based on pricing strategy"""
        
        capacity = event_data['venueCapacity']
        expected_crowd = event_data['expectedCrowd']
        optimal_price = pricing_analysis['optimalPrice']
        
        # Conservative, optimistic, and realistic projections
        conservative_attendance = int(expected_crowd * 0.7)
        realistic_attendance = expected_crowd
        optimistic_attendance = min(capacity, int(expected_crowd * 1.2))
        
        return {
            "conservative": {
                "attendance": conservative_attendance,
                "revenue": conservative_attendance * optimal_price,
                "probability": "80%"
            },
            "realistic": {
                "attendance": realistic_attendance,
                "revenue": realistic_attendance * optimal_price,
                "probability": "60%"
            },
            "optimistic": {
                "attendance": optimistic_attendance,
                "revenue": optimistic_attendance * optimal_price,
                "probability": "30%"
            }
        }
    
    def _assess_event_risks(self, event_data, capacity_ratio):
        """Comprehensive risk assessment for the event"""
        
        risks = []
        
        # Overcrowding risk
        if capacity_ratio > 0.9:
            risks.append({
                "type": "Overcrowding",
                "level": "High",
                "mitigation": "Implement strict entry control and real-time capacity monitoring"
            })
        
        # Weather risk (for outdoor events)
        if "outdoor" in event_data.get('venue', '').lower():
            risks.append({
                "type": "Weather",
                "level": "Medium",
                "mitigation": "Prepare backup indoor venue or weather protection"
            })
        
        # Security risk based on event type
        if event_data['eventType'] in ["Concert", "Sports"]:
            risks.append({
                "type": "Security",
                "level": "Medium",
                "mitigation": "Deploy adequate security personnel and bag checking"
            })
        
        # Technical risk for conferences/workshops
        if event_data['eventType'] in ["Conference", "Workshop"]:
            risks.append({
                "type": "Technical",
                "level": "Low",
                "mitigation": "Ensure backup AV equipment and technical support"
            })
        
        return {
            "identifiedRisks": risks,
            "overallRiskLevel": self._calculate_overall_risk(risks),
            "contingencyPlan": self._generate_contingency_plan(risks)
        }
    
    def _generate_recommendations(self, event_data, crowd_analysis, risk_analysis):
        """Generate actionable recommendations for event success"""
        
        recommendations = []
        
        # Capacity-based recommendations
        if crowd_analysis['riskLevel'] == "High":
            recommendations.append("Consider increasing venue capacity or limiting ticket sales")
        
        # Pricing recommendations
        if event_data['baseTicketPrice'] < 200:
            recommendations.append("Consider premium add-ons to increase revenue per attendee")
        
        # Marketing recommendations
        if event_data['targetAudience'] == "Students":
            recommendations.append("Leverage social media and campus partnerships for promotion")
        
        # Operational recommendations
        recommendations.append("Implement digital check-in system for faster entry processing")
        recommendations.append("Set up dedicated customer support during booking period")
        
        return recommendations
    
    # Helper methods
    def _parse_duration(self, duration_str):
        """Parse duration string to hours"""
        duration_str = duration_str.lower()
        if "hour" in duration_str:
            return int(duration_str.split()[0])
        elif "day" in duration_str:
            return int(duration_str.split()[0]) * 8  # Assume 8 hours per day
        return 4  # Default
    
    def _calculate_wait_time(self, capacity_ratio, event_type):
        """Calculate expected wait time based on capacity and event type"""
        base_wait = capacity_ratio * 15  # Base wait in minutes
        
        if event_type == "Concert":
            base_wait *= 1.5  # Concerts typically have longer waits
        elif event_type == "Conference":
            base_wait *= 0.8  # Conferences are more organized
        
        return f"{int(base_wait)} minutes"
    
    def _optimize_time_slots(self, preferred_slot, duration_hours):
        """Optimize time slots based on preferences and duration"""
        
        slot_recommendations = {
            "Morning": "Best for workshops and conferences - high attention span",
            "Afternoon": "Good for exhibitions and networking events",
            "Evening": "Ideal for concerts and entertainment events"
        }
        
        return {
            "recommended": preferred_slot,
            "reasoning": slot_recommendations.get(preferred_slot, "Standard timing"),
            "alternativeSlots": [slot for slot in slot_recommendations.keys() if slot != preferred_slot]
        }
    
    def _suggest_breaks(self, duration_hours):
        """Suggest break schedule based on event duration"""
        
        if duration_hours <= 2:
            return "No breaks needed"
        elif duration_hours <= 4:
            return "One 15-minute break at midpoint"
        elif duration_hours <= 6:
            return "Two 15-minute breaks and one 30-minute lunch break"
        else:
            return "Multiple breaks: 15-min every 2 hours, 1-hour lunch break"
    
    def _calculate_overall_risk(self, risks):
        """Calculate overall risk level from individual risks"""
        
        if not risks:
            return "Low"
        
        high_risks = sum(1 for risk in risks if risk['level'] == "High")
        medium_risks = sum(1 for risk in risks if risk['level'] == "Medium")
        
        if high_risks > 0:
            return "High"
        elif medium_risks > 1:
            return "Medium"
        else:
            return "Low"
    
    def _generate_contingency_plan(self, risks):
        """Generate contingency plan based on identified risks"""
        
        plan = []
        
        for risk in risks:
            plan.append(f"{risk['type']}: {risk['mitigation']}")
        
        # Add general contingency measures
        plan.append("Emergency contact list and evacuation procedures")
        plan.append("Real-time communication system for staff coordination")
        
        return plan