import React, { useState, useEffect } from 'react'

const Header = ({ onNavigate, apiStatus, currentView }) => {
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
      ? 'bg-background/95 backdrop-blur-md shadow-lg translate-y-0'
      : 'bg-transparent -translate-y-full'
      }`}>
      <div className="max-w-screen-2xl mx-auto flex justify-between items-center py-4 px-4 sm:px-6 lg:px-12">
        <div className="flex items-center space-x-3">
          <img src="/assets/logSage_newlogo_2.png" alt="LogSage Logo" className="h-8 w-8" />
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('home'); }}
            className="text-2xl font-bold text-deepgreen font-heading"
          >
            LogSage
          </a>
        </div>

        <nav className="hidden lg:flex items-center space-x-10 text-deepgreen/80">
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('home'); }}
            className="hover:text-deepgreen transition-colors"
          >
            Home
          </a>
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('dashboard'); }}
            className="hover:text-deepgreen transition-colors"
          >
            Dashboard
          </a>
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('features'); }}
            className="hover:text-deepgreen transition-colors"
          >
            Features
          </a>
          <a
            href="#"
            onClick={(e) => { e.preventDefault(); handleNavigation('docs'); }}
            className="hover:text-deepgreen transition-colors"
          >
            Docs
          </a>
        </nav>


      </div>
    </header>
  )
}

export default Header