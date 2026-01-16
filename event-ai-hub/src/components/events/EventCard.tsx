import { Event } from '@/types';
import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Calendar, MapPin, Users, Clock, AlertTriangle } from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import { format } from 'date-fns';

interface EventCardProps {
  event: Event;
}

export function EventCard({ event }: EventCardProps) {
  const navigate = useNavigate();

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
    <Card className="group overflow-hidden border-0 shadow-lg hover:shadow-xl transition-all duration-300 hover:-translate-y-1 card-gradient">
      <div className="relative h-48 overflow-hidden">
        <img
          src={event.imageUrl}
          alt={event.name}
          className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-foreground/80 via-transparent to-transparent" />
        
        {/* Category Badge */}
        <Badge className="absolute top-3 left-3 bg-primary/90 text-primary-foreground backdrop-blur-sm">
          {event.type}
        </Badge>

        {/* Featured Badge */}
        {event.featured && (
          <Badge className="absolute top-3 right-3 bg-accent/90 text-accent-foreground backdrop-blur-sm">
            Featured
          </Badge>
        )}

        {/* Price */}
        <div className="absolute bottom-3 left-3 right-3 flex items-end justify-between">
          <div className="text-primary-foreground">
            <p className="text-2xl font-display font-bold">₹{event.basePrice.toLocaleString()}</p>
            <p className="text-xs text-primary-foreground/80">onwards</p>
          </div>
          {event.aiInsights && (
            <div className={`flex items-center gap-1 px-2 py-1 rounded-full text-xs font-medium border ${getRiskBadgeClass(event.aiInsights.crowdRisk)}`}>
              <AlertTriangle className="w-3 h-3" />
              {event.aiInsights.crowdRisk} Risk
            </div>
          )}
        </div>
      </div>

      <CardContent className="p-5">
        <h3 className="font-display text-lg font-bold mb-2 line-clamp-1 group-hover:text-primary transition-colors">
          {event.name}
        </h3>

        <div className="space-y-2 mb-4">
          <div className="flex items-center gap-2 text-sm text-muted-foreground">
            <Calendar className="w-4 h-4 text-primary" />
            <span>{format(new Date(event.date), 'MMM dd, yyyy • h:mm a')}</span>
          </div>
          <div className="flex items-center gap-2 text-sm text-muted-foreground">
            <MapPin className="w-4 h-4 text-accent" />
            <span className="line-clamp-1">{event.venue}</span>
          </div>
          <div className="flex items-center gap-2 text-sm text-muted-foreground">
            <Users className="w-4 h-4 text-success" />
            <span>{event.availableSeats.toLocaleString()} seats available</span>
          </div>
        </div>

        <div className="flex items-center gap-2">
          <Button
            variant="hero"
            className="flex-1"
            onClick={() => navigate(`/events/${event.id}`)}
          >
            Book Now
          </Button>
          <Button
            variant="outline"
            size="icon"
            onClick={() => navigate(`/events/${event.id}`)}
          >
            <Clock className="w-4 h-4" />
          </Button>
        </div>
      </CardContent>
    </Card>
  );
}
