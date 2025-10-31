import React, { useState, useEffect } from 'react'

const Header = ({ onNavigate, darkMode, setDarkMode, apiStatus, currentView }) => {
  const [isScrolled, setIsScrolled] = useState(false)
  const [isHoveringTop, setIsHoveringTop] = useState(false)

  useEffect(() => {
    const handleScroll = () => {
      setIsScrolled(window.scrollY > 100)
    }
    window.addEventListener('scroll', handleScroll)
    return () => window.removeEventListener('scroll', handleScroll)
  }, [])

  useEffect(() => {
    const handleMouseMove = (e) => {
      // Show header when mouse is near top (within 50px)
      setIsHoveringTop(e.clientY < 50)
    }
    window.addEventListener('mousemove', handleMouseMove)
    return () => window.removeEventListener('mousemove', handleMouseMove)
  }, [])

  const handleNavigation = (view) => {
    window.scrollTo({ top: 0, behavior: 'smooth' })
    onNavigate(view)
  }

  // Hide header on home page unless scrolled or hovering top, always show on other pages
  const shouldShowHeader = currentView !== 'home' || isScrolled || isHoveringTop

  return (
    <header className={`fixed top-0 left-0 right-0 z-50 transition-all duration-500 ${shouldShowHeader
        ? 'bg-background/95 dark:bg-deepgreen/95 backdrop-blur-md shadow-lg translate-y-0'
        : 'bg-transparent -translate-y-full'
      }`}>
      <div className="max-w-screen-2xl mx-auto flex justify-between items-center py-4 px-4 sm:px-6 lg:px-12">
        <div className="flex items-center space-x-3">
          <img src="/assets/LogSage_logo_clear.png" alt="LogSage Logo" className="h-8 w-8" />
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('home'); }}
            className="text-2xl font-bold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300"
          >
            LogSage
          </a>
        </div>

        {/* Backend Status - Shows when scrolled */}
        {isScrolled && apiStatus && (
          <div className={`hidden md:flex items-center space-x-2 px-4 py-2 rounded-full border text-xs font-medium ${apiStatus.connected
              ? 'bg-green-50 text-black border-green-500 shadow-[0_0_15px_rgba(34,197,94,0.6)]'
              : 'bg-yellow-50 border-yellow-200 text-yellow-700 dark:bg-yellow-900/30 dark:border-yellow-700 dark:text-yellow-400'
            }`}>
            <div className={`w-2 h-2 rounded-full ${apiStatus.connected ? 'bg-green-500' : 'bg-yellow-500'} animate-pulse`}></div>
            <span>
              {apiStatus.connected ? 'Backend Connected' : 'Backend Offline'}
            </span>
          </div>
        )}


        <nav className="hidden lg:flex items-center space-x-10 text-deepgreen/80 dark:text-offwhite/80">
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('home'); }}
            className="hover:text-deepgreen dark:hover:text-gold transition-colors"
          >
            Home
          </a>
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('dashboard'); }}
            className="hover:text-deepgreen dark:hover:text-gold transition-colors"
          >
            Dashboard
          </a>
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('features'); }}
            className="hover:text-deepgreen dark:hover:text-gold transition-colors"
          >
            Features
          </a>
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('docs'); }}
            className="hover:text-deepgreen dark:hover:text-gold transition-colors"
          >
            Docs
          </a>
        </nav>

        <div className="flex items-center space-x-4">
          {/* Dark Mode Toggle */}
          <button
            onClick={() => setDarkMode(!darkMode)}
            className="relative inline-flex items-center h-8 w-16 rounded-full transition-colors duration-300 focus:outline-none focus:ring-2 focus:ring-gold focus:ring-offset-2 bg-deepgreen/20 dark:bg-gold/30"
            aria-label="Toggle dark mode"
          >
            <span
              className={`inline-block h-6 w-6 transform rounded-full transition-transform duration-300 ${darkMode
                  ? 'translate-x-9 bg-gold shadow-lg'
                  : 'translate-x-1 bg-olive shadow-md'
                }`}
            >
              {darkMode ? (
                <svg className="h-6 w-6 text-deepgreen p-1" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M17.293 13.293A8 8 0 016.707 2.707a8.001 8.001 0 1010.586 10.586z" />
                </svg>
              ) : (
                <svg className="h-6 w-6 text-offwhite p-1" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 2a1 1 0 011 1v1a1 1 0 11-2 0V3a1 1 0 011-1zm4 8a4 4 0 11-8 0 4 4 0 018 0zm-.464 4.95l.707.707a1 1 0 001.414-1.414l-.707-.707a1 1 0 00-1.414 1.414zm2.12-10.607a1 1 0 010 1.414l-.706.707a1 1 0 11-1.414-1.414l.707-.707a1 1 0 011.414 0zM17 11a1 1 0 100-2h-1a1 1 0 100 2h1zm-7 4a1 1 0 011 1v1a1 1 0 11-2 0v-1a1 1 0 011-1zM5.05 6.464A1 1 0 106.465 5.05l-.708-.707a1 1 0 00-1.414 1.414l.707.707zm1.414 8.486l-.707.707a1 1 0 01-1.414-1.414l.707-.707a1 1 0 011.414 1.414zM4 11a1 1 0 100-2H3a1 1 0 000 2h1z" clipRule="evenodd" />
                </svg>
              )}
            </span>
          </button>
        </div>
      </div>
    </header>
  )
}

export default Header