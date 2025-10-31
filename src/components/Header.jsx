import React from 'react'

const Header = ({ onNavigate }) => {
  return (
    <header className="flex justify-between items-center py-6 px-4 sm:px-6 lg:px-12">
      <div className="flex items-center space-x-3">
        <img src="/assets/LogSage_logo_clear.png" alt="LogSage Logo" className="h-8 w-8" />
        <a 
          href="#" 
          onClick={(e) => { e.preventDefault(); onNavigate('home'); }}
          className="text-2xl font-bold text-deepgreen font-heading"
        >
          LogSage
        </a>
      </div>
      
      <nav className="hidden lg:flex items-center space-x-10 text-deepgreen/80">
        <a 
          href="#" 
          onClick={(e) => { e.preventDefault(); onNavigate('home'); }}
          className="hover:text-deepgreen transition-colors"
        >
          Home
        </a>
        <a 
          href="#" 
          onClick={(e) => { e.preventDefault(); onNavigate('dashboard'); }}
          className="hover:text-deepgreen transition-colors"
        >
          Dashboard
        </a>
        <a 
          href="#" 
          onClick={(e) => { e.preventDefault(); onNavigate('features'); }}
          className="hover:text-deepgreen transition-colors"
        >
          Features
        </a>
        <a 
          href="#" 
          onClick={(e) => { e.preventDefault(); onNavigate('docs'); }}
          className="hover:text-deepgreen transition-colors"
        >
          Docs
        </a>
      </nav>
      
      <button 
        onClick={() => onNavigate('upload')}
        className="bg-olive text-offwhite font-bold py-3 px-6 rounded-full hover:bg-gold transition-all duration-300 transform hover:scale-105 shadow-md hover:shadow-lg"
      >
        Upload Log
      </button>
    </header>
  )
}

export default Header