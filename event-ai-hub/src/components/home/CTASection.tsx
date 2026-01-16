import { Button } from '@/components/ui/button';
import { ArrowRight, Sparkles } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

export function CTASection() {
  const navigate = useNavigate();

  return (
    <section className="py-20">
      <div className="container mx-auto px-4">
        <div className="relative rounded-3xl overflow-hidden hero-gradient p-12 md:p-20">
          {/* Background Effects */}
          <div className="absolute inset-0 overflow-hidden">
            <div className="absolute top-0 right-0 w-96 h-96 bg-accent/20 rounded-full blur-3xl" />
            <div className="absolute bottom-0 left-0 w-72 h-72 bg-primary/20 rounded-full blur-3xl" />
          </div>

          <div className="relative z-10 max-w-3xl mx-auto text-center">
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/10 backdrop-blur-lg border border-white/20 mb-6">
              <Sparkles className="w-4 h-4 text-accent" />
              <span className="text-sm font-medium text-white/90">Start Creating Events Today</span>
            </div>

            <h2 className="font-display text-3xl md:text-5xl font-bold text-white mb-6">
              Ready to Host Your Next
              <span className="block text-accent">Amazing Event?</span>
            </h2>

            <p className="text-lg text-white/70 mb-8 max-w-xl mx-auto">
              Join thousands of event organizers using AI-powered tools to create, manage, and sell tickets for unforgettable experiences.
            </p>

            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Button
                variant="accent"
                size="xl"
                onClick={() => navigate('/signup')}
                className="gap-2"
              >
                Get Started Free
                <ArrowRight className="w-5 h-5" />
              </Button>
              <Button
                variant="glass"
                size="xl"
                onClick={() => navigate('/events')}
              >
                Browse Events
              </Button>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
