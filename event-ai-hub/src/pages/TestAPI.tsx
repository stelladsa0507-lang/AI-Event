import { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { apiService } from '@/services/api';
import { CheckCircle, XCircle, Loader2, Sparkles, Calendar, Users, Shield } from 'lucide-react';

export default function TestAPI() {
  const [connectionStatus, setConnectionStatus] = useState('checking');
  const [testResults, setTestResults] = useState({});
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    checkConnection();
  }, []);

  const checkConnection = async () => {
    try {
      const response = await fetch('http://localhost:8000/');
      const data = await response.json();
      
      if (data.message === 'AI Event Management API is running') {
        setConnectionStatus('connected');
      } else {
        setConnectionStatus('error');
      }
    } catch (error) {
      setConnectionStatus('error');
    }
  };

  const runTests = async () => {
    setLoading(true);
    const results = {};

    // Test 1: Get Events
    try {
      const eventsResponse = await apiService.getEvents();
      results.getEvents = {
        success: true,
        data: eventsResponse,
        message: `Found ${eventsResponse.events?.length || 0} events`
      };
    } catch (error) {
      results.getEvents = {
        success: false,
        error: error.message
      };
    }

    // Test 2: Create Event
    try {
      const eventData = {
        eventName: "Test AI Conference",
        eventType: "Conference",
        venue: "Test Convention Center",
        venueCapacity: 1000,
        expectedCrowd: 800,
        eventDuration: "6 hours",
        targetAudience: "Professionals",
        preferredTimeSlot: "Morning",
        baseTicketPrice: 1500,
        eventDate: "2024-12-15",
        eventTime: "09:00",
        description: "Test event for API validation"
      };
      
      const createResponse = await apiService.createEvent(eventData);
      results.createEvent = {
        success: true,
        data: createResponse,
        message: "Event created with AI insights"
      };
    } catch (error) {
      results.createEvent = {
        success: false,
        error: error.message
      };
    }

    setTestResults(results);
    setLoading(false);
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'connected':
        return <CheckCircle className="w-5 h-5 text-green-500" />;
      case 'error':
        return <XCircle className="w-5 h-5 text-red-500" />;
      default:
        return <Loader2 className="w-5 h-5 text-gray-500 animate-spin" />;
    }
  };

  const getStatusText = (status) => {
    switch (status) {
      case 'connected':
        return 'Backend Connected';
      case 'error':
        return 'Backend Disconnected';
      default:
        return 'Checking Connection...';
    }
  };

  return (
    <div className="min-h-screen bg-background p-8">
      <div className="max-w-4xl mx-auto space-y-8">
        <div className="text-center">
          <h1 className="font-display text-3xl font-bold mb-2">
            Backend <span className="gradient-text">API Test</span>
          </h1>
          <p className="text-muted-foreground">
            Test the connection and functionality of your AI Event Management backend
          </p>
        </div>

        {/* Connection Status */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              {getStatusIcon(connectionStatus)}
              {getStatusText(connectionStatus)}
            </CardTitle>
            <CardDescription>
              Backend API running on http://localhost:8000
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="flex gap-4">
              <Button onClick={checkConnection} variant="outline">
                Recheck Connection
              </Button>
              <Button 
                onClick={runTests} 
                disabled={connectionStatus !== 'connected' || loading}
                className="gap-2"
              >
                {loading ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <Sparkles className="w-4 h-4" />
                )}
                Run API Tests
              </Button>
            </div>
          </CardContent>
        </Card>

        {/* Test Results */}
        {Object.keys(testResults).length > 0 && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Get Events Test */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Calendar className="w-5 h-5" />
                  Get Events
                  {testResults.getEvents?.success ? (
                    <Badge className="bg-green-100 text-green-800">Success</Badge>
                  ) : (
                    <Badge className="bg-red-100 text-red-800">Failed</Badge>
                  )}
                </CardTitle>
              </CardHeader>
              <CardContent>
                {testResults.getEvents?.success ? (
                  <div className="space-y-2">
                    <p className="text-sm text-green-600">{testResults.getEvents.message}</p>
                    <pre className="text-xs bg-gray-100 p-2 rounded overflow-auto max-h-32">
                      {JSON.stringify(testResults.getEvents.data, null, 2)}
                    </pre>
                  </div>
                ) : (
                  <p className="text-sm text-red-600">{testResults.getEvents?.error}</p>
                )}
              </CardContent>
            </Card>

            {/* Create Event Test */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Sparkles className="w-5 h-5" />
                  AI Event Creation
                  {testResults.createEvent?.success ? (
                    <Badge className="bg-green-100 text-green-800">Success</Badge>
                  ) : (
                    <Badge className="bg-red-100 text-red-800">Failed</Badge>
                  )}
                </CardTitle>
              </CardHeader>
              <CardContent>
                {testResults.createEvent?.success ? (
                  <div className="space-y-2">
                    <p className="text-sm text-green-600">{testResults.createEvent.message}</p>
                    {testResults.createEvent.data?.aiIntelligence && (
                      <div className="space-y-1">
                        <p className="text-xs font-medium">AI Insights:</p>
                        <div className="text-xs space-y-1">
                          <div>Crowd Risk: <Badge className="text-xs">{testResults.createEvent.data.aiIntelligence.crowdRisk}</Badge></div>
                          <div>Max Tickets/User: {testResults.createEvent.data.aiIntelligence.suggestedMaxTicketsPerUser}</div>
                          <div>Pricing: {testResults.createEvent.data.aiIntelligence.pricingRangeSuggestion}</div>
                        </div>
                      </div>
                    )}
                  </div>
                ) : (
                  <p className="text-sm text-red-600">{testResults.createEvent?.error}</p>
                )}
              </CardContent>
            </Card>
          </div>
        )}

        {/* Instructions */}
        <Card>
          <CardHeader>
            <CardTitle>Backend Status</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <h4 className="font-medium mb-2">✅ Features Working</h4>
                <ul className="text-sm text-muted-foreground space-y-1">
                  <li>• AI event intelligence</li>
                  <li>• Event creation</li>
                  <li>• API endpoints</li>
                  <li>• CORS configuration</li>
                </ul>
              </div>
              <div>
                <h4 className="font-medium mb-2">🚀 Ready to Use</h4>
                <ul className="text-sm text-muted-foreground space-y-1">
                  <li>• Create events with AI</li>
                  <li>• View events list</li>
                  <li>• Admin dashboard</li>
                  <li>• Full integration</li>
                </ul>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}