export interface User {
  id: string;
  name: string;
  email: string;
  phone?: string;
  role: 'user' | 'admin';
  loginAttempts: number;
  isBlocked: boolean;
  createdAt: Date;
}

export interface Event {
  id: string;
  name: string;
  type: 'Conference' | 'Concert' | 'Workshop' | 'Sports' | 'Exhibition' | 'College Fest';
  description: string;
  venue: string;
  venueCapacity: number;
  expectedCrowd: number;
  date: Date;
  duration: string;
  targetAudience: string;
  timeSlot: 'Morning' | 'Afternoon' | 'Evening' | 'Night';
  basePrice: number;
  availableSeats: number;
  imageUrl: string;
  category: string;
  featured?: boolean;
  aiInsights?: AIEventInsights;
  createdBy: string;
  createdAt: Date;
}

export interface AIEventInsights {
  crowdRisk: 'Low' | 'Medium' | 'High';
  suggestedMaxTicketsPerUser: number;
  pricingRangeSuggestion: string;
  agendaSuggestion: string[];
}

export interface Booking {
  id: string;
  userId: string;
  eventId: string;
  ticketCount: number;
  totalAmount: number;
  bookingTime: Date;
  timeTaken: number;
  status: 'confirmed' | 'cancelled' | 'pending';
  qrCode: string;
  fraudScore?: number;
  riskLevel?: 'Low' | 'Medium' | 'High' | 'Very High';
}

export interface FraudLog {
  id: string;
  userId: string;
  bookingId?: string;
  action: string;
  fraudScore: number;
  riskLevel: string;
  details: Record<string, any>;
  timestamp: Date;
}

export interface QRScan {
  id: string;
  bookingId: string;
  scannedAt: Date;
  isValid: boolean;
  scanLocation?: string;
}

export type RiskLevel = 'Low' | 'Medium' | 'High' | 'Very High';
