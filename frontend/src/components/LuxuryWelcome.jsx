import React, { useState } from 'react';
import { Search, User, Sparkles } from 'lucide-react';
import { Button } from './ui/button';
import DressCarousel from './DressCarousel';
import DressDescriptionBox from './DressDescriptionBox';

const LuxuryWelcome = () => {
  const [currentDress, setCurrentDress] = useState(null);

  const handleThemeChange = (dress) => {
    setCurrentDress(dress);
  };

  return (
    <div 
      className="min-h-screen relative overflow-hidden transition-all duration-1000"
      style={{
        background: currentDress 
          ? `radial-gradient(ellipse at top, ${currentDress.themeColor}40 0%, ${currentDress.accentColor}20 50%, #000000 100%)`
          : 'radial-gradient(ellipse at top, #1a1a2e40 0%, #16213e20 50%, #000000 100%)'
      }}
    >
      {/* Background Pattern */}
      <div className="absolute inset-0 opacity-5">
        <div className="absolute inset-0" style={{
          backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.1'%3E%3Ccircle cx='30' cy='30' r='1'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`,
          backgroundSize: '60px 60px'
        }} />
      </div>

      {/* Main Content */}
      <div className="relative z-10 min-h-screen flex flex-col">
        {/* Header */}
        <header className="p-8">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2">
              <Sparkles className="w-8 h-8 text-white" />
              <span className="text-2xl font-bold text-white tracking-wide">LuxeRental</span>
            </div>
            <nav className="hidden md:flex items-center space-x-8 text-white/80">
              <a href="#" className="hover:text-white transition-colors">Collections</a>
              <a href="#" className="hover:text-white transition-colors">About</a>
              <a href="#" className="hover:text-white transition-colors">Contact</a>
            </nav>
          </div>
        </header>

        {/* Featured Title */}
        <div className="text-center px-8 mb-12">
          <h1 className="text-6xl md:text-8xl font-black text-white tracking-tight">
            FEATURED
          </h1>
          <div className="w-32 h-1 bg-gradient-to-r from-transparent via-white to-transparent mx-auto mt-4 opacity-50"></div>
        </div>

        {/* Main Content Area */}
        <div className="flex-1 relative">
          {/* Carousel Background */}
          <div className="absolute inset-0 mx-8 md:mx-16 rounded-3xl overflow-hidden shadow-2xl">
            <DressCarousel onThemeChange={handleThemeChange} />
          </div>

          {/* Floating Description Box */}
          <DressDescriptionBox dress={currentDress} isVisible={!!currentDress} />

          {/* Center Buttons */}
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="bg-black/20 backdrop-blur-xl border border-white/20 rounded-3xl p-8 shadow-2xl">
              <div className="space-y-6">
                <Button 
                  size="lg" 
                  className="w-72 h-16 text-lg font-semibold bg-white/10 hover:bg-white/20 backdrop-blur-sm border border-white/30 text-white transition-all duration-300 hover:scale-105 hover:shadow-2xl"
                >
                  <Search className="w-5 h-5 mr-3" />
                  Explore Rental Items
                </Button>
                
                <Button 
                  size="lg" 
                  variant="outline"
                  className="w-72 h-16 text-lg font-semibold bg-transparent hover:bg-white/10 border-2 border-white/50 text-white transition-all duration-300 hover:scale-105 hover:shadow-2xl"
                >
                  <User className="w-5 h-5 mr-3" />
                  Login
                </Button>
              </div>
              
              {/* Decorative elements */}
              <div className="absolute -top-2 -right-2 w-4 h-4 bg-white/30 rounded-full animate-pulse"></div>
              <div className="absolute -bottom-2 -left-2 w-3 h-3 bg-white/20 rounded-full animate-pulse delay-300"></div>
            </div>
          </div>
        </div>

        {/* Bottom Section */}
        <div className="p-8 text-center">
          <p className="text-white/60 text-sm">
            Discover luxury fashion rentals • Premium designer dresses • Unforgettable moments
          </p>
        </div>
      </div>

      {/* Floating Particles */}
      <div className="absolute inset-0 pointer-events-none">
        {[...Array(20)].map((_, i) => (
          <div
            key={i}
            className="absolute w-1 h-1 bg-white/20 rounded-full animate-pulse"
            style={{
              left: `${Math.random() * 100}%`,
              top: `${Math.random() * 100}%`,
              animationDelay: `${Math.random() * 3}s`,
              animationDuration: `${2 + Math.random() * 3}s`
            }}
          />
        ))}
      </div>
    </div>
  );
};

export default LuxuryWelcome;