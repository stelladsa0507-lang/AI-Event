import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { User } from '@/types';

interface AuthContextType {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  login: (email: string, password: string) => Promise<void>;
  signup: (name: string, email: string, password: string) => Promise<void>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

// Mock user data for demo
const mockUsers: Record<string, { password: string; user: User }> = {
  'admin@eventix.com': {
    password: 'admin123',
    user: {
      id: 'admin-1',
      name: 'Admin User',
      email: 'admin@eventix.com',
      role: 'admin',
      loginAttempts: 0,
      isBlocked: false,
      createdAt: new Date(),
    },
  },
  'user@eventix.com': {
    password: 'user123',
    user: {
      id: 'user-1',
      name: 'John Doe',
      email: 'user@eventix.com',
      phone: '+919876543210',
      role: 'user',
      loginAttempts: 0,
      isBlocked: false,
      createdAt: new Date(),
    },
  },
};

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Check for stored session
    const storedUser = localStorage.getItem('eventix_user');
    if (storedUser) {
      setUser(JSON.parse(storedUser));
    }
    setIsLoading(false);
  }, []);

  const login = async (email: string, password: string) => {
    setIsLoading(true);
    
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    const userData = mockUsers[email.toLowerCase()];
    if (userData && userData.password === password) {
      setUser(userData.user);
      localStorage.setItem('eventix_user', JSON.stringify(userData.user));
    } else {
      throw new Error('Invalid email or password');
    }
    
    setIsLoading(false);
  };

  const signup = async (name: string, email: string, password: string) => {
    setIsLoading(true);
    
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    if (mockUsers[email.toLowerCase()]) {
      setIsLoading(false);
      throw new Error('Email already exists');
    }
    
    const newUser: User = {
      id: `user-${Date.now()}`,
      name,
      email,
      role: 'user',
      loginAttempts: 0,
      isBlocked: false,
      createdAt: new Date(),
    };
    
    mockUsers[email.toLowerCase()] = { password, user: newUser };
    setUser(newUser);
    localStorage.setItem('eventix_user', JSON.stringify(newUser));
    setIsLoading(false);
  };

  const logout = () => {
    setUser(null);
    localStorage.removeItem('eventix_user');
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        isLoading,
        isAuthenticated: !!user,
        login,
        signup,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}
