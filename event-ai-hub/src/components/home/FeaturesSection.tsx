import { Shield, Brain, QrCode, BarChart3, Ticket, Clock } from 'lucide-react';

const features = [
  {
    icon: Brain,
    title: 'AI Event Intelligence',
    description: 'Smart recommendations for crowd management, pricing optimization, and agenda planning.',
    gradient: 'from-primary to-primary-glow',
  },
  {
    icon: Shield,
    title: 'Fraud Detection',
    description: 'Advanced ML-powered system using Isolation Forest to detect and prevent fraudulent bookings.',
    gradient: 'from-success to-emerald-400',
  },
  {
    icon: QrCode,
    title: 'Secure QR Tickets',
    description: 'One-time scan validation with duplicate detection for foolproof event entry.',
    gradient: 'from-accent to-warning',
  },
  {
    icon: BarChart3,
    title: 'Real-time Analytics',
    description: 'Live dashboards for event organizers with booking trends and risk monitoring.',
    gradient: 'from-violet-500 to-purple-600',
  },
  {
    icon: Ticket,
    title: 'Seamless Booking',
    description: 'Fast and secure ticket booking with multiple payment options and instant confirmation.',
    gradient: 'from-pink-500 to-rose-600',
  },
  {
    icon: Clock,
    title: 'Smart Scheduling',
    description: 'AI-suggested optimal timing based on audience behavior and historical data.',
    gradient: 'from-cyan-500 to-blue-600',
  },
];

export function FeaturesSection() {
  return (
    <section className="py-20 bg-secondary/30">
      <div className="container mx-auto px-4">
        <div className="text-center mb-16">
          <span className="text-sm font-semibold text-primary uppercase tracking-wider">Features</span>
          <h2 className="font-display text-3xl md:text-4xl font-bold mt-2">
            Powered by <span className="gradient-text">Artificial Intelligence</span>
          </h2>
          <p className="text-muted-foreground mt-4 max-w-2xl mx-auto">
            Experience the future of event management with our cutting-edge AI technology
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature, index) => (
            <div
              key={feature.title}
              className="group p-6 rounded-2xl bg-card border border-border/50 hover:border-primary/30 hover:shadow-xl transition-all duration-300 animate-fade-in"
              style={{ animationDelay: `${index * 0.1}s` }}
            >
              <div className={`w-14 h-14 rounded-xl bg-gradient-to-br ${feature.gradient} flex items-center justify-center mb-4 shadow-lg group-hover:scale-110 transition-transform`}>
                <feature.icon className="w-7 h-7 text-white" />
              </div>
              <h3 className="font-display text-xl font-bold mb-2">{feature.title}</h3>
              <p className="text-muted-foreground">{feature.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
