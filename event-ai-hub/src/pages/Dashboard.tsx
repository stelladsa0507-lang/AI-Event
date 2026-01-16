import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Header } from '@/components/layout/Header';
import { Footer } from '@/components/layout/Footer';
import { useAuth } from '@/contexts/AuthContext';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { 
  Ticket, Calendar, MapPin, QrCode, Download, 
  Clock, User, Settings, LogOut, ChevronRight 
} from 'lucide-react';
import { format } from 'date-fns';

// Mock bookings data
const mockBookings = [
  {
    id: 'booking-1',
    eventName: 'Tech Conference 2026',
    eventImage: 'https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=400&q=80',
    venue: 'Bangalore International Exhibition Centre',
    date: new Date('2026-03-15T09:00:00'),
    ticketCount: 2,
    totalAmount: 6118,
    status: 'confirmed',
    qrCode: 'QR-TC2026-001',
  },
  {
    id: 'booking-2',
    eventName: 'Arijit Singh Live',
    eventImage: 'https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=400&q=80',
    venue: 'DY Patil Stadium, Mumbai',
    date: new Date('2026-04-20T18:00:00'),
    ticketCount: 4,
    totalAmount: 6116,
    status: 'confirmed',
    qrCode: 'QR-ASL2026-042',
  },
];

export default function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('upcoming');

  if (!user) {
    navigate('/login');
    return null;
  }

  const upcomingBookings = mockBookings.filter(
    (b) => new Date(b.date) > new Date() && b.status === 'confirmed'
  );
  const pastBookings = mockBookings.filter(
    (b) => new Date(b.date) <= new Date() || b.status !== 'confirmed'
  );

  return (
    <div className="min-h-screen bg-background">
      <Header />

      <main className="py-8">
        <div className="container mx-auto px-4">
          <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
            {/* Sidebar */}
            <div className="lg:col-span-1">
              <div className="bg-card rounded-2xl border border-border p-6 sticky top-24">
                {/* Profile Section */}
                <div className="text-center mb-6">
                  <div className="w-20 h-20 rounded-full bg-gradient-to-br from-primary to-primary-glow flex items-center justify-center mx-auto mb-4">
                    <span className="text-2xl font-bold text-primary-foreground">
                      {user.name.charAt(0).toUpperCase()}
                    </span>
                  </div>
                  <h2 className="font-display text-xl font-bold">{user.name}</h2>
                  <p className="text-sm text-muted-foreground">{user.email}</p>
                  <Badge className="mt-2" variant={user.role === 'admin' ? 'default' : 'secondary'}>
                    {user.role === 'admin' ? 'Admin' : 'User'}
                  </Badge>
                </div>

                {/* Stats */}
                <div className="grid grid-cols-2 gap-4 mb-6">
                  <div className="text-center p-3 rounded-xl bg-muted/50">
                    <p className="text-2xl font-bold text-primary">{mockBookings.length}</p>
                    <p className="text-xs text-muted-foreground">Total Bookings</p>
                  </div>
                  <div className="text-center p-3 rounded-xl bg-muted/50">
                    <p className="text-2xl font-bold text-success">{upcomingBookings.length}</p>
                    <p className="text-xs text-muted-foreground">Upcoming</p>
                  </div>
                </div>

                {/* Navigation */}
                <nav className="space-y-2">
                  <button className="w-full flex items-center gap-3 px-4 py-3 rounded-xl bg-primary/10 text-primary font-medium">
                    <Ticket className="w-5 h-5" />
                    My Bookings
                  </button>
                  <button className="w-full flex items-center gap-3 px-4 py-3 rounded-xl hover:bg-muted/50 text-muted-foreground transition-colors">
                    <User className="w-5 h-5" />
                    Profile
                  </button>
                  <button className="w-full flex items-center gap-3 px-4 py-3 rounded-xl hover:bg-muted/50 text-muted-foreground transition-colors">
                    <Settings className="w-5 h-5" />
                    Settings
                  </button>
                  {user.role === 'admin' && (
                    <button
                      onClick={() => navigate('/admin')}
                      className="w-full flex items-center gap-3 px-4 py-3 rounded-xl hover:bg-muted/50 text-muted-foreground transition-colors"
                    >
                      <Settings className="w-5 h-5" />
                      Admin Panel
                    </button>
                  )}
                  <button
                    onClick={logout}
                    className="w-full flex items-center gap-3 px-4 py-3 rounded-xl hover:bg-destructive/10 text-destructive transition-colors"
                  >
                    <LogOut className="w-5 h-5" />
                    Logout
                  </button>
                </nav>
              </div>
            </div>

            {/* Main Content */}
            <div className="lg:col-span-3">
              <div className="flex items-center justify-between mb-6">
                <h1 className="font-display text-2xl md:text-3xl font-bold">
                  My <span className="gradient-text">Bookings</span>
                </h1>
                <Button variant="hero" onClick={() => navigate('/events')}>
                  Book New Event
                </Button>
              </div>

              {/* Tabs */}
              <div className="flex gap-4 mb-6">
                <button
                  onClick={() => setActiveTab('upcoming')}
                  className={`px-4 py-2 rounded-lg font-medium transition-colors ${
                    activeTab === 'upcoming'
                      ? 'bg-primary text-primary-foreground'
                      : 'bg-muted text-muted-foreground hover:bg-muted/80'
                  }`}
                >
                  Upcoming ({upcomingBookings.length})
                </button>
                <button
                  onClick={() => setActiveTab('past')}
                  className={`px-4 py-2 rounded-lg font-medium transition-colors ${
                    activeTab === 'past'
                      ? 'bg-primary text-primary-foreground'
                      : 'bg-muted text-muted-foreground hover:bg-muted/80'
                  }`}
                >
                  Past ({pastBookings.length})
                </button>
              </div>

              {/* Bookings List */}
              <div className="space-y-4">
                {(activeTab === 'upcoming' ? upcomingBookings : pastBookings).length > 0 ? (
                  (activeTab === 'upcoming' ? upcomingBookings : pastBookings).map((booking) => (
                    <div
                      key={booking.id}
                      className="bg-card rounded-2xl border border-border p-6 hover:shadow-lg transition-all"
                    >
                      <div className="flex flex-col md:flex-row gap-6">
                        {/* Event Image */}
                        <div className="w-full md:w-48 h-32 rounded-xl overflow-hidden flex-shrink-0">
                          <img
                            src={booking.eventImage}
                            alt={booking.eventName}
                            className="w-full h-full object-cover"
                          />
                        </div>

                        {/* Event Details */}
                        <div className="flex-1">
                          <div className="flex items-start justify-between mb-3">
                            <div>
                              <h3 className="font-display text-xl font-bold mb-1">{booking.eventName}</h3>
                              <Badge className={booking.status === 'confirmed' ? 'bg-success/10 text-success border-success/20' : 'bg-muted text-muted-foreground'}>
                                {booking.status === 'confirmed' ? 'Confirmed' : booking.status}
                              </Badge>
                            </div>
                            <div className="text-right">
                              <p className="font-bold text-lg">₹{booking.totalAmount.toLocaleString()}</p>
                              <p className="text-sm text-muted-foreground">{booking.ticketCount} tickets</p>
                            </div>
                          </div>

                          <div className="grid grid-cols-2 md:grid-cols-3 gap-4 mb-4">
                            <div className="flex items-center gap-2 text-sm text-muted-foreground">
                              <Calendar className="w-4 h-4 text-primary" />
                              <span>{format(new Date(booking.date), 'MMM dd, yyyy')}</span>
                            </div>
                            <div className="flex items-center gap-2 text-sm text-muted-foreground">
                              <Clock className="w-4 h-4 text-accent" />
                              <span>{format(new Date(booking.date), 'h:mm a')}</span>
                            </div>
                            <div className="flex items-center gap-2 text-sm text-muted-foreground">
                              <MapPin className="w-4 h-4 text-success" />
                              <span className="truncate">{booking.venue.split(',')[0]}</span>
                            </div>
                          </div>

                          <div className="flex flex-wrap gap-3">
                            <Button variant="outline" size="sm" className="gap-2">
                              <QrCode className="w-4 h-4" />
                              View QR Code
                            </Button>
                            <Button variant="ghost" size="sm" className="gap-2">
                              <Download className="w-4 h-4" />
                              Download Ticket
                            </Button>
                          </div>
                        </div>
                      </div>
                    </div>
                  ))
                ) : (
                  <div className="text-center py-16">
                    <div className="w-20 h-20 rounded-full bg-muted flex items-center justify-center mx-auto mb-4">
                      <Ticket className="w-10 h-10 text-muted-foreground" />
                    </div>
                    <h3 className="font-display text-xl font-bold mb-2">
                      No {activeTab} bookings
                    </h3>
                    <p className="text-muted-foreground mb-4">
                      {activeTab === 'upcoming'
                        ? "You don't have any upcoming events. Start exploring!"
                        : "You haven't attended any events yet."}
                    </p>
                    <Button variant="hero" onClick={() => navigate('/events')}>
                      Browse Events
                    </Button>
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
