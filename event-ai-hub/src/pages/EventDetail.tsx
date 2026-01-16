import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Header } from '@/components/layout/Header';
import { Footer } from '@/components/layout/Footer';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { mockEvents } from '@/data/mockEvents';
import { useAuth } from '@/contexts/AuthContext';
import { useToast } from '@/hooks/use-toast';
import { 
  Calendar, MapPin, Clock, Users, AlertTriangle, 
  Share2, Heart, Minus, Plus, Shield, CheckCircle, 
  ArrowLeft, Ticket
} from 'lucide-react';
import { format } from 'date-fns';

export default function EventDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { isAuthenticated } = useAuth();
  const { toast } = useToast();
  const [ticketCount, setTicketCount] = useState(1);
  const [isBooking, setIsBooking] = useState(false);

  const event = mockEvents.find((e) => e.id === id);

  if (!event) {
    return (
      <div className="min-h-screen bg-background">
        <Header />
        <div className="container mx-auto px-4 py-20 text-center">
          <h1 className="font-display text-3xl font-bold mb-4">Event Not Found</h1>
          <Button onClick={() => navigate('/events')}>Browse Events</Button>
        </div>
        <Footer />
      </div>
    );
  }

  const maxTickets = event.aiInsights?.suggestedMaxTicketsPerUser || 5;
  const totalPrice = event.basePrice * ticketCount;

  const handleBooking = async () => {
    if (!isAuthenticated) {
      toast({
        title: 'Login Required',
        description: 'Please login to book tickets',
        variant: 'destructive',
      });
      navigate('/login');
      return;
    }

    setIsBooking(true);
    
    // Simulate booking process
    await new Promise((resolve) => setTimeout(resolve, 2000));
    
    toast({
      title: 'Booking Confirmed! 🎉',
      description: `You have booked ${ticketCount} ticket(s) for ${event.name}`,
    });
    
    setIsBooking(false);
    navigate('/dashboard');
  };

  const getRiskBadgeClass = (risk: string) => {
    switch (risk) {
      case 'Low':
        return 'risk-low';
      case 'Medium':
        return 'risk-medium';
      case 'High':
        return 'risk-high';
      default:
        return 'risk-low';
    }
  };

  return (
    <div className="min-h-screen bg-background">
      <Header />

      <main>
        {/* Hero Section */}
        <div className="relative h-[50vh] min-h-[400px]">
          <img
            src={event.imageUrl}
            alt={event.name}
            className="w-full h-full object-cover"
          />
          <div className="absolute inset-0 bg-gradient-to-t from-foreground via-foreground/50 to-transparent" />
          
          <button
            onClick={() => navigate(-1)}
            className="absolute top-6 left-6 w-10 h-10 rounded-full bg-white/10 backdrop-blur-lg flex items-center justify-center text-white hover:bg-white/20 transition-colors"
          >
            <ArrowLeft className="w-5 h-5" />
          </button>

          <div className="absolute top-6 right-6 flex gap-2">
            <button className="w-10 h-10 rounded-full bg-white/10 backdrop-blur-lg flex items-center justify-center text-white hover:bg-white/20 transition-colors">
              <Heart className="w-5 h-5" />
            </button>
            <button className="w-10 h-10 rounded-full bg-white/10 backdrop-blur-lg flex items-center justify-center text-white hover:bg-white/20 transition-colors">
              <Share2 className="w-5 h-5" />
            </button>
          </div>

          <div className="absolute bottom-0 left-0 right-0 p-6 md:p-12">
            <div className="container mx-auto">
              <div className="flex flex-wrap gap-2 mb-4">
                <Badge className="bg-primary/90 text-primary-foreground">{event.type}</Badge>
                <Badge className="bg-accent/90 text-accent-foreground">{event.category}</Badge>
              </div>
              <h1 className="font-display text-3xl md:text-5xl font-bold text-white mb-4">
                {event.name}
              </h1>
            </div>
          </div>
        </div>

        {/* Content Section */}
        <div className="container mx-auto px-4 py-8">
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            {/* Left Column - Event Details */}
            <div className="lg:col-span-2 space-y-8">
              {/* Quick Info */}
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <div className="p-4 rounded-xl bg-card border border-border">
                  <Calendar className="w-5 h-5 text-primary mb-2" />
                  <p className="text-sm text-muted-foreground">Date</p>
                  <p className="font-semibold">{format(new Date(event.date), 'MMM dd, yyyy')}</p>
                </div>
                <div className="p-4 rounded-xl bg-card border border-border">
                  <Clock className="w-5 h-5 text-accent mb-2" />
                  <p className="text-sm text-muted-foreground">Time</p>
                  <p className="font-semibold">{format(new Date(event.date), 'h:mm a')}</p>
                </div>
                <div className="p-4 rounded-xl bg-card border border-border">
                  <MapPin className="w-5 h-5 text-success mb-2" />
                  <p className="text-sm text-muted-foreground">Venue</p>
                  <p className="font-semibold truncate">{event.venue.split(',')[0]}</p>
                </div>
                <div className="p-4 rounded-xl bg-card border border-border">
                  <Users className="w-5 h-5 text-warning mb-2" />
                  <p className="text-sm text-muted-foreground">Available</p>
                  <p className="font-semibold">{event.availableSeats.toLocaleString()} seats</p>
                </div>
              </div>

              {/* Description */}
              <div className="bg-card rounded-2xl border border-border p-6">
                <h2 className="font-display text-xl font-bold mb-4">About This Event</h2>
                <p className="text-muted-foreground leading-relaxed">{event.description}</p>
              </div>

              {/* AI Insights */}
              {event.aiInsights && (
                <div className="bg-card rounded-2xl border border-border p-6">
                  <div className="flex items-center gap-2 mb-4">
                    <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-primary to-primary-glow flex items-center justify-center">
                      <Shield className="w-4 h-4 text-primary-foreground" />
                    </div>
                    <h2 className="font-display text-xl font-bold">AI Event Intelligence</h2>
                  </div>

                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
                    <div className="p-4 rounded-xl bg-muted/50">
                      <div className="flex items-center justify-between mb-2">
                        <span className="text-sm text-muted-foreground">Crowd Risk Level</span>
                        <span className={`px-2 py-1 rounded-full text-xs font-medium border ${getRiskBadgeClass(event.aiInsights.crowdRisk)}`}>
                          <AlertTriangle className="w-3 h-3 inline mr-1" />
                          {event.aiInsights.crowdRisk}
                        </span>
                      </div>
                    </div>
                    <div className="p-4 rounded-xl bg-muted/50">
                      <p className="text-sm text-muted-foreground">Max Tickets/User</p>
                      <p className="font-semibold">{event.aiInsights.suggestedMaxTicketsPerUser} tickets</p>
                    </div>
                    <div className="p-4 rounded-xl bg-muted/50">
                      <p className="text-sm text-muted-foreground">Suggested Price Range</p>
                      <p className="font-semibold">{event.aiInsights.pricingRangeSuggestion}</p>
                    </div>
                    <div className="p-4 rounded-xl bg-muted/50">
                      <p className="text-sm text-muted-foreground">Expected Attendance</p>
                      <p className="font-semibold">{event.expectedCrowd.toLocaleString()} people</p>
                    </div>
                  </div>

                  <div>
                    <p className="text-sm font-semibold mb-3">Suggested Agenda</p>
                    <div className="space-y-2">
                      {event.aiInsights.agendaSuggestion.map((item, index) => (
                        <div key={index} className="flex items-center gap-3">
                          <div className="w-6 h-6 rounded-full bg-primary/10 text-primary flex items-center justify-center text-xs font-bold">
                            {index + 1}
                          </div>
                          <span className="text-sm">{item}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              )}
            </div>

            {/* Right Column - Booking Card */}
            <div className="lg:col-span-1">
              <div className="sticky top-24 bg-card rounded-2xl border border-border p-6 shadow-xl">
                <div className="flex items-baseline gap-2 mb-6">
                  <span className="font-display text-3xl font-bold">₹{event.basePrice.toLocaleString()}</span>
                  <span className="text-muted-foreground">/ ticket</span>
                </div>

                <div className="space-y-4 mb-6">
                  <div className="flex items-center justify-between">
                    <span className="font-medium">Number of Tickets</span>
                    <div className="flex items-center gap-3">
                      <button
                        onClick={() => setTicketCount(Math.max(1, ticketCount - 1))}
                        className="w-8 h-8 rounded-lg bg-muted flex items-center justify-center hover:bg-muted/80 transition-colors"
                        disabled={ticketCount <= 1}
                      >
                        <Minus className="w-4 h-4" />
                      </button>
                      <span className="font-bold text-lg w-8 text-center">{ticketCount}</span>
                      <button
                        onClick={() => setTicketCount(Math.min(maxTickets, ticketCount + 1))}
                        className="w-8 h-8 rounded-lg bg-muted flex items-center justify-center hover:bg-muted/80 transition-colors"
                        disabled={ticketCount >= maxTickets}
                      >
                        <Plus className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                  <p className="text-xs text-muted-foreground">Maximum {maxTickets} tickets per booking</p>
                </div>

                <div className="border-t border-border pt-4 mb-6">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-muted-foreground">Subtotal</span>
                    <span>₹{(event.basePrice * ticketCount).toLocaleString()}</span>
                  </div>
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-muted-foreground">Convenience Fee</span>
                    <span>₹{Math.round(event.basePrice * ticketCount * 0.02).toLocaleString()}</span>
                  </div>
                  <div className="flex items-center justify-between font-bold text-lg pt-2 border-t border-border">
                    <span>Total</span>
                    <span className="gradient-text">₹{Math.round(totalPrice * 1.02).toLocaleString()}</span>
                  </div>
                </div>

                <Button
                  variant="hero"
                  size="xl"
                  className="w-full gap-2"
                  onClick={handleBooking}
                  disabled={isBooking || event.availableSeats === 0}
                >
                  {isBooking ? (
                    <>Processing...</>
                  ) : (
                    <>
                      <Ticket className="w-5 h-5" />
                      Book Now
                    </>
                  )}
                </Button>

                <div className="mt-4 flex items-center justify-center gap-2 text-sm text-success">
                  <Shield className="w-4 h-4" />
                  <span>AI Fraud Protection Active</span>
                </div>

                <div className="mt-6 space-y-2">
                  {[
                    'Instant confirmation',
                    'Secure QR code ticket',
                    'Free cancellation (48hrs before)',
                  ].map((feature) => (
                    <div key={feature} className="flex items-center gap-2 text-sm text-muted-foreground">
                      <CheckCircle className="w-4 h-4 text-success" />
                      <span>{feature}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
