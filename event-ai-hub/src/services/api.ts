const API_BASE_URL = 'http://localhost:8000';

// Mock token for development
const MOCK_TOKEN = 'test-token';

class ApiService {
  private getHeaders() {
    return {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${MOCK_TOKEN}`
    };
  }

  async createEvent(eventData: any) {
    const response = await fetch(`${API_BASE_URL}/api/events/create`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify(eventData)
    });
    return response.json();
  }

  async getEvents() {
    const response = await fetch(`${API_BASE_URL}/api/events`);
    return response.json();
  }

  async getEvent(eventId: string) {
    const response = await fetch(`${API_BASE_URL}/api/events/${eventId}`);
    return response.json();
  }

  async createBooking(bookingData: any) {
    const response = await fetch(`${API_BASE_URL}/api/bookings/create`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify(bookingData)
    });
    return response.json();
  }

  async getUserBookings(userId: string) {
    const response = await fetch(`${API_BASE_URL}/api/bookings/user/${userId}`, {
      headers: this.getHeaders()
    });
    return response.json();
  }

  async validateQR(qrData: any) {
    const response = await fetch(`${API_BASE_URL}/api/qr/validate`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify(qrData)
    });
    return response.json();
  }

  async getAdminDashboard() {
    const response = await fetch(`${API_BASE_URL}/api/admin/dashboard`, {
      headers: this.getHeaders()
    });
    return response.json();
  }

  async createUserProfile(profileData: any) {
    const response = await fetch(`${API_BASE_URL}/api/users/profile`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify(profileData)
    });
    return response.json();
  }
}

export const apiService = new ApiService();