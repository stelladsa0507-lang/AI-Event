import { mockEvents } from '@/data/mockEvents';
import { EventCard } from './EventCard';
import { Button } from '@/components/ui/button';
import { ArrowRight, Sparkles } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

export function FeaturedEvents() {
  const navigate = useNavigate();
  const featuredEvents = mockEvents.filter(event => event.featured).slice(0, 4);

  return (
    <section className="py-20">
      <div className="container mx-auto px-4">
        <div className="flex flex-col md:flex-row md:items-end justify-between mb-12">
          <div>
            <div className="flex items-center gap-2 mb-2">
              <Sparkles className="w-5 h-5 text-accent" />
              <span className="text-sm font-semibold text-accent uppercase tracking-wider">Featured</span>
            </div>
            <h2 className="font-display text-3xl md:text-4xl font-bold">
              Trending <span className="gradient-text">Events</span>
            </h2>
            <p className="text-muted-foreground mt-2 max-w-lg">
              Discover the most anticipated events handpicked by our AI recommendation engine
            </p>
          </div>
          <Button
            variant="ghost"
            className="mt-4 md:mt-0 group"
            onClick={() => navigate('/events')}
          >
            View All Events
            <ArrowRight className="w-4 h-4 ml-2 group-hover:translate-x-1 transition-transform" />
          </Button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {featuredEvents.map((event, index) => (
            <div
              key={event.id}
              className="animate-fade-in"
              style={{ animationDelay: `${index * 0.1}s` }}
            >
              <EventCard event={event} />
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
