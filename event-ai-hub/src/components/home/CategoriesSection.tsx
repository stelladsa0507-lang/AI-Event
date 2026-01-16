import { Music, Briefcase, GraduationCap, Trophy, Palette, Building } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

const categories = [
  {
    name: 'Concerts',
    icon: Music,
    count: 234,
    color: 'from-pink-500 to-rose-600',
    image: 'https://images.unsplash.com/photo-1470229722913-7c0e2dbbafd3?w=400&q=80',
  },
  {
    name: 'Conferences',
    icon: Briefcase,
    count: 156,
    color: 'from-blue-500 to-indigo-600',
    image: 'https://images.unsplash.com/photo-1505373877841-8d25f7d46678?w=400&q=80',
  },
  {
    name: 'College Fests',
    icon: GraduationCap,
    count: 89,
    color: 'from-green-500 to-emerald-600',
    image: 'https://images.unsplash.com/photo-1523580494863-6f3031224c94?w=400&q=80',
  },
  {
    name: 'Sports',
    icon: Trophy,
    count: 178,
    color: 'from-orange-500 to-amber-600',
    image: 'https://images.unsplash.com/photo-1461896836934- voices-voice-messages-audio-waves-sound-radio-music?w=400&q=80',
  },
  {
    name: 'Art & Culture',
    icon: Palette,
    count: 67,
    color: 'from-purple-500 to-violet-600',
    image: 'https://images.unsplash.com/photo-1460661419201-fd4cecdf8a8b?w=400&q=80',
  },
  {
    name: 'Exhibitions',
    icon: Building,
    count: 45,
    color: 'from-cyan-500 to-teal-600',
    image: 'https://images.unsplash.com/photo-1531058020387-3be344556be6?w=400&q=80',
  },
];

export function CategoriesSection() {
  const navigate = useNavigate();

  return (
    <section className="py-20">
      <div className="container mx-auto px-4">
        <div className="text-center mb-12">
          <span className="text-sm font-semibold text-accent uppercase tracking-wider">Categories</span>
          <h2 className="font-display text-3xl md:text-4xl font-bold mt-2">
            Explore by <span className="gradient-text-accent">Event Type</span>
          </h2>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
          {categories.map((category, index) => (
            <button
              key={category.name}
              onClick={() => navigate(`/events?category=${category.name}`)}
              className="group relative h-48 rounded-2xl overflow-hidden animate-fade-in"
              style={{ animationDelay: `${index * 0.1}s` }}
            >
              <img
                src={category.image}
                alt={category.name}
                className="absolute inset-0 w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
              />
              <div className={`absolute inset-0 bg-gradient-to-t ${category.color} opacity-80 group-hover:opacity-90 transition-opacity`} />
              
              <div className="relative h-full flex flex-col items-center justify-center text-white p-4">
                <div className="w-12 h-12 rounded-full bg-white/20 backdrop-blur-sm flex items-center justify-center mb-3 group-hover:scale-110 transition-transform">
                  <category.icon className="w-6 h-6" />
                </div>
                <h3 className="font-display font-bold text-lg">{category.name}</h3>
                <p className="text-sm text-white/80">{category.count} Events</p>
              </div>
            </button>
          ))}
        </div>
      </div>
    </section>
  );
}
