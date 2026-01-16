import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Header } from '@/components/layout/Header';
import { Footer } from '@/components/layout/Footer';
import { useAuth } from '@/contexts/AuthContext';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { Input } from '@/components/ui/input';
import { apiService } from '@/services/api';
import {
  LayoutDashboard, Calendar, Users, Shield, AlertTriangle,
  Plus, Search, MoreVertical, Eye, Edit, Trash2, BarChart3,
  TrendingUp, UserX, QrCode, ChevronRight
} from 'lucide-react';
import { format } from 'date-fns';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';

// Mock fraud data
const mockFraudAlerts = [
  {
    id: 'fraud-1',
    userId: 'user-123',
    userName: 'Suspicious User',
    action: 'Rapid booking attempt',
    fraudScore: 0.89,
    riskLevel: 'High',
    timestamp: new Date('2026-01-10T14:30:00'),
  },
  {
    id: 'fraud-2',
    userId: 'user-456',
    userName: 'Bot Account',
    action: 'Duplicate QR scan detected',
    fraudScore: 0.95,
    riskLevel: 'Very High',
    timestamp: new Date('2026-01-10T12:15:00'),
  },
  {
    id: 'fraud-3',
    userId: 'user-789',
    userName: 'Test User',
    action: 'Multiple failed payments',
    fraudScore: 0.62,
    riskLevel: 'Medium',
    timestamp: new Date('2026-01-10T10:45:00'),
  },
];

export default function Admin() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('dashboard');
  const [searchQuery, setSearchQuery] = useState('');
  const [dashboardData, setDashboardData] = useState(null);
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboardData();
    loadEvents();
  }, []);

  const loadDashboardData = async () => {
    try {
      const data = await apiService.getAdminDashboard();
      setDashboardData(data);
    } catch (error) {
      console.error('Failed to load dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadEvents = async () => {
    try {
      const data = await apiService.getEvents();
      setEvents(data.events || []);
    } catch (error) {
      console.error('Failed to load events:', error);
    }
  };

  const stats = [
    { label: 'Total Events', value: dashboardData?.statistics?.totalEvents || '0', change: '+12%', icon: Calendar, color: 'text-primary' },
    { label: 'Total Bookings', value: dashboardData?.statistics?.totalBookings || '0', change: '+23%', icon: BarChart3, color: 'text-success' },
    { label: 'Active Users', value: '5,234', change: '+8%', icon: Users, color: 'text-accent' },
    { label: 'Fraud Blocked', value: dashboardData?.statistics?.fraudAlertsCount || '0', change: '-15%', icon: Shield, color: 'text-warning' },
  ];

  if (!user || user.role !== 'admin') {
    navigate('/dashboard');
    return null;
  }

  const getRiskBadgeClass = (risk: string) => {
    switch (risk) {
      case 'Low':
        return 'bg-success/10 text-success border-success/20';
      case 'Medium':
        return 'bg-warning/10 text-warning border-warning/20';
      case 'High':
        return 'bg-destructive/10 text-destructive border-destructive/20';
      case 'Very High':
        return 'bg-destructive text-destructive-foreground';
      default:
        return 'bg-muted text-muted-foreground';
    }
  };

  return (
    <div className="min-h-screen bg-background">
      <Header />

      <main className="py-8">
        <div className="container mx-auto px-4">
          <div className="grid grid-cols-1 lg:grid-cols-5 gap-8">
            {/* Sidebar */}
            <div className="lg:col-span-1">
              <div className="bg-card rounded-2xl border border-border p-4 sticky top-24">
                <nav className="space-y-1">
                  {[
                    { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
                    { id: 'events', label: 'Events', icon: Calendar },
                    { id: 'users', label: 'Users', icon: Users },
                    { id: 'fraud', label: 'Fraud Alerts', icon: Shield },
                  ].map((item) => (
                    <button
                      key={item.id}
                      onClick={() => setActiveTab(item.id)}
                      className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl font-medium transition-colors ${
                        activeTab === item.id
                          ? 'bg-primary text-primary-foreground'
                          : 'hover:bg-muted/50 text-muted-foreground'
                      }`}
                    >
                      <item.icon className="w-5 h-5" />
                      {item.label}
                    </button>
                  ))}
                </nav>
              </div>
            </div>

            {/* Main Content */}
            <div className="lg:col-span-4">
              {/* Dashboard View */}
              {activeTab === 'dashboard' && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between">
                    <h1 className="font-display text-2xl md:text-3xl font-bold">
                      Admin <span className="gradient-text">Dashboard</span>
                    </h1>
                    <Button variant="hero" className="gap-2">
                      <Plus className="w-4 h-4" />
                      Create Event
                    </Button>
                  </div>

                  {/* Stats Grid */}
                  <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                    {stats.map((stat) => (
                      <div
                        key={stat.label}
                        className="bg-card rounded-2xl border border-border p-6 hover:shadow-lg transition-all"
                      >
                        <div className="flex items-start justify-between mb-4">
                          <div className={`w-12 h-12 rounded-xl bg-gradient-to-br from-primary/10 to-primary/5 flex items-center justify-center ${stat.color}`}>
                            <stat.icon className="w-6 h-6" />
                          </div>
                          <Badge variant="secondary" className="text-xs">
                            <TrendingUp className="w-3 h-3 mr-1" />
                            {stat.change}
                          </Badge>
                        </div>
                        <p className="text-2xl font-display font-bold mb-1">{stat.value}</p>
                        <p className="text-sm text-muted-foreground">{stat.label}</p>
                      </div>
                    ))}
                  </div>

                  {/* Recent Activity */}
                  <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                    {/* Recent Events */}
                    <div className="bg-card rounded-2xl border border-border p-6">
                      <div className="flex items-center justify-between mb-4">
                        <h2 className="font-display text-lg font-bold">Recent Events</h2>
                        <Button variant="ghost" size="sm" onClick={() => setActiveTab('events')}>
                          View All
                          <ChevronRight className="w-4 h-4 ml-1" />
                        </Button>
                      </div>
                      <div className="space-y-4">
                        {events.slice(0, 3).map((event) => (
                          <div key={event.eventId} className="flex items-center gap-4">
                            <div className="w-12 h-12 rounded-lg bg-gradient-to-br from-primary/20 to-primary/10 flex items-center justify-center">
                              <Calendar className="w-6 h-6 text-primary" />
                            </div>
                            <div className="flex-1 min-w-0">
                              <p className="font-medium truncate">{event.eventName}</p>
                              <p className="text-sm text-muted-foreground">
                                {event.eventDate}
                              </p>
                            </div>
                            <Badge>{event.availableTickets} seats</Badge>
                          </div>
                        ))}
                      </div>
                    </div>

                    {/* Fraud Alerts */}
                    <div className="bg-card rounded-2xl border border-border p-6">
                      <div className="flex items-center justify-between mb-4">
                        <h2 className="font-display text-lg font-bold">Fraud Alerts</h2>
                        <Button variant="ghost" size="sm" onClick={() => setActiveTab('fraud')}>
                          View All
                          <ChevronRight className="w-4 h-4 ml-1" />
                        </Button>
                      </div>
                      <div className="space-y-4">
                        {dashboardData?.recentFraudAlerts?.slice(0, 3).map((alert) => (
                          <div key={alert.logId || alert.userId} className="flex items-center gap-4">
                            <div className="w-10 h-10 rounded-full bg-destructive/10 flex items-center justify-center">
                              <AlertTriangle className="w-5 h-5 text-destructive" />
                            </div>
                            <div className="flex-1 min-w-0">
                              <p className="font-medium truncate">{alert.action}</p>
                              <p className="text-sm text-muted-foreground">{alert.userId}</p>
                            </div>
                            <Badge className={getRiskBadgeClass(alert.riskLevel)}>
                              {alert.riskLevel}
                            </Badge>
                          </div>
                        )) || (
                          <p className="text-muted-foreground text-center py-4">No recent fraud alerts</p>
                        )}
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {/* Events View */}
              {activeTab === 'events' && (
                <div className="space-y-6">
                  <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                    <h1 className="font-display text-2xl md:text-3xl font-bold">
                      Manage <span className="gradient-text">Events</span>
                    </h1>
                    <div className="flex gap-3">
                      <div className="relative flex-1 md:w-64">
                        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                        <Input
                          placeholder="Search events..."
                          value={searchQuery}
                          onChange={(e) => setSearchQuery(e.target.value)}
                          className="pl-9"
                        />
                      </div>
                      <Button variant="hero" className="gap-2">
                        <Plus className="w-4 h-4" />
                        Create Event
                      </Button>
                    </div>
                  </div>

                  <div className="bg-card rounded-2xl border border-border overflow-hidden">
                    <div className="overflow-x-auto">
                      <table className="w-full">
                        <thead className="bg-muted/50">
                          <tr>
                            <th className="text-left px-6 py-4 text-sm font-semibold">Event</th>
                            <th className="text-left px-6 py-4 text-sm font-semibold">Date</th>
                            <th className="text-left px-6 py-4 text-sm font-semibold">Type</th>
                            <th className="text-left px-6 py-4 text-sm font-semibold">Seats</th>
                            <th className="text-left px-6 py-4 text-sm font-semibold">Risk</th>
                            <th className="text-right px-6 py-4 text-sm font-semibold">Actions</th>
                          </tr>
                        </thead>
                        <tbody className="divide-y divide-border">
                          {events.map((event) => (
                            <tr key={event.eventId} className="hover:bg-muted/30 transition-colors">
                              <td className="px-6 py-4">
                                <div className="flex items-center gap-3">
                                  <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-primary/20 to-primary/10 flex items-center justify-center">
                                    <Calendar className="w-5 h-5 text-primary" />
                                  </div>
                                  <div>
                                    <p className="font-medium">{event.eventName}</p>
                                    <p className="text-sm text-muted-foreground">{event.venue}</p>
                                  </div>
                                </div>
                              </td>
                              <td className="px-6 py-4 text-sm">
                                {event.eventDate}
                              </td>
                              <td className="px-6 py-4">
                                <Badge variant="secondary">{event.eventType}</Badge>
                              </td>
                              <td className="px-6 py-4 text-sm">
                                {event.availableTickets?.toLocaleString()}
                              </td>
                              <td className="px-6 py-4">
                                {event.aiIntelligence && (
                                  <Badge className={getRiskBadgeClass(event.aiIntelligence.crowdRisk)}>
                                    {event.aiIntelligence.crowdRisk}
                                  </Badge>
                                )}
                              </td>
                              <td className="px-6 py-4 text-right">
                                <DropdownMenu>
                                  <DropdownMenuTrigger asChild>
                                    <Button variant="ghost" size="icon">
                                      <MoreVertical className="w-4 h-4" />
                                    </Button>
                                  </DropdownMenuTrigger>
                                  <DropdownMenuContent align="end" className="bg-popover">
                                    <DropdownMenuItem>
                                      <Eye className="w-4 h-4 mr-2" />
                                      View
                                    </DropdownMenuItem>
                                    <DropdownMenuItem>
                                      <Edit className="w-4 h-4 mr-2" />
                                      Edit
                                    </DropdownMenuItem>
                                    <DropdownMenuItem className="text-destructive">
                                      <Trash2 className="w-4 h-4 mr-2" />
                                      Delete
                                    </DropdownMenuItem>
                                  </DropdownMenuContent>
                                </DropdownMenu>
                              </td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  </div>
                </div>
              )}

              {/* Fraud Alerts View */}
              {activeTab === 'fraud' && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between">
                    <h1 className="font-display text-2xl md:text-3xl font-bold">
                      Fraud <span className="gradient-text">Detection</span>
                    </h1>
                    <Badge className="bg-success/10 text-success border-success/20 gap-1">
                      <div className="w-2 h-2 rounded-full bg-success animate-pulse" />
                      AI Monitoring Active
                    </Badge>
                  </div>

                  {/* Fraud Stats */}
                  <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                    <div className="bg-card rounded-xl border border-border p-4">
                      <p className="text-sm text-muted-foreground">Total Alerts</p>
                      <p className="text-2xl font-bold">156</p>
                    </div>
                    <div className="bg-card rounded-xl border border-border p-4">
                      <p className="text-sm text-muted-foreground">High Risk</p>
                      <p className="text-2xl font-bold text-destructive">23</p>
                    </div>
                    <div className="bg-card rounded-xl border border-border p-4">
                      <p className="text-sm text-muted-foreground">Blocked Users</p>
                      <p className="text-2xl font-bold text-warning">8</p>
                    </div>
                    <div className="bg-card rounded-xl border border-border p-4">
                      <p className="text-sm text-muted-foreground">False Positives</p>
                      <p className="text-2xl font-bold text-success">12</p>
                    </div>
                  </div>

                  {/* Alerts List */}
                  <div className="bg-card rounded-2xl border border-border">
                    <div className="p-6 border-b border-border">
                      <h2 className="font-display text-lg font-bold">Recent Fraud Alerts</h2>
                    </div>
                    <div className="divide-y divide-border">
                      {mockFraudAlerts.map((alert) => (
                        <div key={alert.id} className="p-6 hover:bg-muted/30 transition-colors">
                          <div className="flex flex-col md:flex-row md:items-center gap-4">
                            <div className="flex items-center gap-4 flex-1">
                              <div className="w-12 h-12 rounded-full bg-destructive/10 flex items-center justify-center flex-shrink-0">
                                <AlertTriangle className="w-6 h-6 text-destructive" />
                              </div>
                              <div>
                                <p className="font-medium">{alert.action}</p>
                                <p className="text-sm text-muted-foreground">
                                  User: {alert.userName} • {format(alert.timestamp, 'MMM dd, yyyy h:mm a')}
                                </p>
                              </div>
                            </div>
                            <div className="flex items-center gap-4">
                              <div className="text-right">
                                <p className="text-sm text-muted-foreground">Fraud Score</p>
                                <p className="font-bold">{(alert.fraudScore * 100).toFixed(0)}%</p>
                              </div>
                              <Badge className={getRiskBadgeClass(alert.riskLevel)}>
                                {alert.riskLevel}
                              </Badge>
                              <DropdownMenu>
                                <DropdownMenuTrigger asChild>
                                  <Button variant="ghost" size="icon">
                                    <MoreVertical className="w-4 h-4" />
                                  </Button>
                                </DropdownMenuTrigger>
                                <DropdownMenuContent align="end" className="bg-popover">
                                  <DropdownMenuItem>
                                    <Eye className="w-4 h-4 mr-2" />
                                    View Details
                                  </DropdownMenuItem>
                                  <DropdownMenuItem>
                                    <UserX className="w-4 h-4 mr-2" />
                                    Block User
                                  </DropdownMenuItem>
                                  <DropdownMenuItem>
                                    <QrCode className="w-4 h-4 mr-2" />
                                    Invalidate Tickets
                                  </DropdownMenuItem>
                                </DropdownMenuContent>
                              </DropdownMenu>
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              )}

              {/* Users View */}
              {activeTab === 'users' && (
                <div className="space-y-6">
                  <h1 className="font-display text-2xl md:text-3xl font-bold">
                    Manage <span className="gradient-text">Users</span>
                  </h1>
                  <div className="bg-card rounded-2xl border border-border p-12 text-center">
                    <Users className="w-16 h-16 text-muted-foreground mx-auto mb-4" />
                    <h3 className="font-display text-xl font-bold mb-2">User Management</h3>
                    <p className="text-muted-foreground">
                      Connect to Lovable Cloud to enable full user management with authentication and role-based access control.
                    </p>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
}
