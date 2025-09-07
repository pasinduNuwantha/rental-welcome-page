import React, { useState, useEffect } from 'react';
import { ChevronLeft, ChevronRight, Loader2 } from 'lucide-react';
import { dressService } from '../services/dressService';

const DressCarousel = ({ onThemeChange }) => {
  const [dresses, setDresses] = useState([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [isTransitioning, setIsTransitioning] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Fetch dresses from API
  useEffect(() => {
    const fetchDresses = async () => {
      try {
        setLoading(true);
        const fetchedDresses = await dressService.getAllDresses(true); // Only featured dresses
        
        // Transform API data to match component expectations
        const transformedDresses = fetchedDresses.map(dress => ({
          id: dress.id,
          name: dress.name,
          description: dress.description,
          image: dress.image,
          themeColor: dress.theme_color,
          accentColor: dress.accent_color,
          pricePerDay: dress.price_per_day,
          sizeAvailable: dress.size_available
        }));
        
        setDresses(transformedDresses);
        setError(null);
      } catch (err) {
        console.error('Failed to fetch dresses:', err);
        setError('Failed to load dresses. Please try again.');
      } finally {
        setLoading(false);
      }
    };

    fetchDresses();
  }, []);

  const goToNext = () => {
    if (isTransitioning || dresses.length === 0) return;
    setIsTransitioning(true);
    setCurrentIndex((prev) => (prev + 1) % dresses.length);
  };

  const goToPrevious = () => {
    if (isTransitioning || dresses.length === 0) return;
    setIsTransitioning(true);
    setCurrentIndex((prev) => (prev - 1 + dresses.length) % dresses.length);
  };

  useEffect(() => {
    const timer = setTimeout(() => setIsTransitioning(false), 500);
    return () => clearTimeout(timer);
  }, [currentIndex]);

  useEffect(() => {
    if (onThemeChange && dresses.length > 0) {
      onThemeChange(dresses[currentIndex]);
    }
  }, [currentIndex, onThemeChange, dresses]);

  // Auto-slide functionality
  useEffect(() => {
    if (dresses.length === 0) return;
    
    const interval = setInterval(() => {
      goToNext();
    }, 4000);

    return () => clearInterval(interval);
  }, [dresses.length]);

  // Loading state
  if (loading) {
    return (
      <div className="relative w-full h-full overflow-hidden bg-gray-900/50 flex items-center justify-center">
        <div className="flex flex-col items-center space-y-4">
          <Loader2 className="w-12 h-12 text-white animate-spin" />
          <p className="text-white/80 text-lg">Loading luxury dresses...</p>
        </div>
      </div>
    );
  }

  // Error state
  if (error) {
    return (
      <div className="relative w-full h-full overflow-hidden bg-gray-900/50 flex items-center justify-center">
        <div className="text-center space-y-4">
          <p className="text-red-400 text-lg">{error}</p>
          <button 
            onClick={() => window.location.reload()} 
            className="px-6 py-2 bg-white/20 hover:bg-white/30 text-white rounded-lg transition-colors"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  // No dresses state
  if (dresses.length === 0) {
    return (
      <div className="relative w-full h-full overflow-hidden bg-gray-900/50 flex items-center justify-center">
        <p className="text-white/80 text-lg">No dresses available</p>
      </div>
    );
  }

  const currentDress = dresses[currentIndex];

  return (
    <div className="relative w-full h-full overflow-hidden">
      {/* Main Image */}
      <div className="relative w-full h-full">
        <img
          src={currentDress.image}
          alt={currentDress.name}
          className={`w-full h-full object-cover transition-all duration-500 ${
            isTransitioning ? 'scale-105 opacity-90' : 'scale-100 opacity-100'
          }`}
          onLoad={() => console.log(`Image loaded: ${currentDress.name}`)}
          onError={(e) => {
            console.error(`Failed to load image: ${currentDress.image}`);
            e.target.src = 'https://via.placeholder.com/800x600/1a1a2e/white?text=Luxury+Dress';
          }}
        />
        
        {/* Overlay gradient */}
        <div 
          className="absolute inset-0 transition-all duration-1000"
          style={{
            background: `linear-gradient(135deg, ${currentDress.themeColor}40 0%, transparent 50%, ${currentDress.accentColor}30 100%)`
          }}
        />
      </div>

      {/* Navigation Arrows */}
      <button
        onClick={goToPrevious}
        className="absolute left-4 top-1/2 -translate-y-1/2 bg-white/20 backdrop-blur-sm p-3 rounded-full hover:bg-white/30 transition-all duration-300 group"
        disabled={isTransitioning}
      >
        <ChevronLeft className="w-6 h-6 text-white group-hover:scale-110 transition-transform" />
      </button>

      <button
        onClick={goToNext}
        className="absolute right-4 top-1/2 -translate-y-1/2 bg-white/20 backdrop-blur-sm p-3 rounded-full hover:bg-white/30 transition-all duration-300 group"
        disabled={isTransitioning}
      >
        <ChevronRight className="w-6 h-6 text-white group-hover:scale-110 transition-transform" />
      </button>

      {/* Dots indicator */}
      <div className="absolute bottom-6 left-1/2 -translate-x-1/2 flex space-x-2">
        {dresses.map((_, index) => (
          <button
            key={index}
            onClick={() => {
              if (!isTransitioning) {
                setIsTransitioning(true);
                setCurrentIndex(index);
              }
            }}
            className={`w-3 h-3 rounded-full transition-all duration-300 ${
              index === currentIndex 
                ? 'bg-white scale-110 shadow-lg' 
                : 'bg-white/50 hover:bg-white/70'
            }`}
          />
        ))}
      </div>
    </div>
  );
};

export default DressCarousel;