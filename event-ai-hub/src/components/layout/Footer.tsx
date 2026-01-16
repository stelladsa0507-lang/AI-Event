import { Link } from 'react-router-dom';
import { Ticket, Facebook, Twitter, Instagram, Linkedin } from 'lucide-react';

export function Footer() {
  return (
    <footer className="bg-foreground text-background">
      <div className="container mx-auto px-4 py-16">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-12">
          {/* Brand */}
          <div className="col-span-1">
            <Link to="/" className="flex items-center gap-2 mb-4">
              <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-primary to-primary-glow flex items-center justify-center">
                <Ticket className="w-5 h-5 text-primary-foreground" />
              </div>
              <span className="font-display text-xl font-bold text-background">EventiX</span>
            </Link>
            <p className="text-sm text-background/60 mb-6">
              Your trusted platform for discovering and booking amazing events. AI-powered fraud detection ensures secure transactions.
            </p>
            <div className="flex gap-4">
              <a href="#" className="w-10 h-10 rounded-full bg-background/10 flex items-center justify-center hover:bg-background/20 transition-colors">
                <Facebook className="w-5 h-5" />
              </a>
              <a href="#" className="w-10 h-10 rounded-full bg-background/10 flex items-center justify-center hover:bg-background/20 transition-colors">
                <Twitter className="w-5 h-5" />
              </a>
              <a href="#" className="w-10 h-10 rounded-full bg-background/10 flex items-center justify-center hover:bg-background/20 transition-colors">
                <Instagram className="w-5 h-5" />
              </a>
              <a href="#" className="w-10 h-10 rounded-full bg-background/10 flex items-center justify-center hover:bg-background/20 transition-colors">
                <Linkedin className="w-5 h-5" />
              </a>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="font-display font-semibold mb-4">Quick Links</h4>
            <ul className="space-y-3">
              <li><Link to="/events" className="text-sm text-background/60 hover:text-background transition-colors">Browse Events</Link></li>
              <li><Link to="/categories" className="text-sm text-background/60 hover:text-background transition-colors">Categories</Link></li>
              <li><Link to="/dashboard" className="text-sm text-background/60 hover:text-background transition-colors">My Bookings</Link></li>
              <li><Link to="/about" className="text-sm text-background/60 hover:text-background transition-colors">About Us</Link></li>
            </ul>
          </div>

          {/* Event Types */}
          <div>
            <h4 className="font-display font-semibold mb-4">Event Types</h4>
            <ul className="space-y-3">
              <li><Link to="/events?type=concert" className="text-sm text-background/60 hover:text-background transition-colors">Concerts</Link></li>
              <li><Link to="/events?type=conference" className="text-sm text-background/60 hover:text-background transition-colors">Conferences</Link></li>
              <li><Link to="/events?type=workshop" className="text-sm text-background/60 hover:text-background transition-colors">Workshops</Link></li>
              <li><Link to="/events?type=sports" className="text-sm text-background/60 hover:text-background transition-colors">Sports</Link></li>
              <li><Link to="/events?type=exhibition" className="text-sm text-background/60 hover:text-background transition-colors">Exhibitions</Link></li>
            </ul>
          </div>

          {/* Support */}
          <div>
            <h4 className="font-display font-semibold mb-4">Support</h4>
            <ul className="space-y-3">
              <li><Link to="/help" className="text-sm text-background/60 hover:text-background transition-colors">Help Center</Link></li>
              <li><Link to="/contact" className="text-sm text-background/60 hover:text-background transition-colors">Contact Us</Link></li>
              <li><Link to="/privacy" className="text-sm text-background/60 hover:text-background transition-colors">Privacy Policy</Link></li>
              <li><Link to="/terms" className="text-sm text-background/60 hover:text-background transition-colors">Terms of Service</Link></li>
            </ul>
          </div>
        </div>

        <div className="border-t border-background/10 mt-12 pt-8 flex flex-col md:flex-row justify-between items-center gap-4">
          <p className="text-sm text-background/60">
            © 2026 EventiX. All rights reserved.
          </p>
          <div className="flex items-center gap-2 text-sm text-background/60">
            <span className="inline-flex items-center gap-1 px-2 py-1 rounded-full bg-success/20 text-success text-xs font-medium">
              <span className="w-2 h-2 rounded-full bg-success animate-pulse"></span>
              AI Fraud Protection Active
            </span>
          </div>
        </div>
      </div>
    </footer>
  );
}
