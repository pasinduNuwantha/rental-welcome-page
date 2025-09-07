import React from 'react';
import { Star, Heart, DollarSign } from 'lucide-react';

const DressDescriptionBox = ({ dress, isVisible }) => {
  if (!dress) return null;

  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
    }).format(price);
  };

  return (
    <div 
      className={`absolute left-8 top-1/2 -translate-y-1/2 bg-white/10 backdrop-blur-xl border border-white/20 rounded-2xl p-6 max-w-sm transition-all duration-700 shadow-2xl ${
        isVisible ? 'opacity-100 translate-x-0' : 'opacity-0 -translate-x-8'
      }`}
      style={{
        background: `linear-gradient(135deg, ${dress.themeColor}20 0%, rgba(255,255,255,0.1) 100%)`
      }}
    >
      <div className="space-y-4">
        {/* Dress Name */}
        <h3 className="text-2xl font-bold text-white tracking-wide">
          {dress.name}
        </h3>
        
        {/* Rating */}
        <div className="flex items-center space-x-1">
          {[...Array(5)].map((_, i) => (
            <Star 
              key={i} 
              className="w-4 h-4 text-yellow-400 fill-current" 
            />
          ))}
          <span className="text-white/80 text-sm ml-2">(4.9)</span>
        </div>

        {/* Price */}
        <div className="flex items-center space-x-2">
          <DollarSign className="w-5 h-5 text-green-400" />
          <span className="text-white font-semibold text-lg">
            {formatPrice(dress.pricePerDay)}/day
          </span>
        </div>

        {/* Description */}
        <p className="text-white/90 text-sm leading-relaxed">
          {dress.description}
        </p>
        
        {/* Sizes Available */}
        {dress.sizeAvailable && dress.sizeAvailable.length > 0 && (
          <div className="space-y-2">
            <p className="text-white/80 text-xs font-medium">Available Sizes:</p>
            <div className="flex flex-wrap gap-1">
              {dress.sizeAvailable.map((size, index) => (
                <span 
                  key={index}
                  className="px-2 py-1 bg-white/20 rounded text-xs text-white font-medium"
                >
                  {size}
                </span>
              ))}
            </div>
          </div>
        )}
        
        {/* Tags */}
        <div className="flex flex-wrap gap-2">
          <span className="px-3 py-1 bg-white/20 rounded-full text-xs text-white font-medium">
            Premium
          </span>
          <span className="px-3 py-1 bg-white/20 rounded-full text-xs text-white font-medium">
            Evening Wear
          </span>
        </div>

        {/* Action buttons */}
        <div className="flex space-x-3 pt-2">
          <button className="flex-1 bg-white/20 hover:bg-white/30 backdrop-blur-sm border border-white/30 rounded-lg py-2 px-4 text-white text-sm font-medium transition-all duration-300 hover:scale-105">
            View Details
          </button>
          <button className="p-2 bg-white/20 hover:bg-white/30 backdrop-blur-sm border border-white/30 rounded-lg transition-all duration-300 hover:scale-105">
            <Heart className="w-4 h-4 text-white" />
          </button>
        </div>
      </div>
    </div>
  );
};

export default DressDescriptionBox;