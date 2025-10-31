import React, { useState, useEffect } from 'react'

const Hero = ({ onNavigate, apiStatus }) => {
  const [currentSection, setCurrentSection] = useState(0)

  useEffect(() => {
    const handleScroll = () => {
      const scrollPosition = window.scrollY
      const windowHeight = window.innerHeight

      if (scrollPosition < windowHeight / 2) {
        setCurrentSection(0)
      } else {
        setCurrentSection(1)
      }
    }

    window.addEventListener('scroll', handleScroll)
    return () => window.removeEventListener('scroll', handleScroll)
  }, [])

  return (
    <>
      {/* Section 1: Hero Landing */}
      <section className="relative h-screen flex items-center justify-center px-4 sm:px-6 lg:px-12 py-20 transition-colors duration-700 bg-gradient-to-br from-background via-background to-olive/5 dark:from-deepgreen dark:via-deepgreen dark:to-olive/10">
        {/* Hero Content */}
        <div className={`w-full max-w-7xl transition-all duration-500 ${currentSection === 0 ? 'opacity-100 translate-y-0' : 'opacity-0 -translate-y-10'}`}>
          <div className="text-center lg:text-left space-y-6 lg:space-y-8">
            <div>
              <h1 className="text-6xl sm:text-7xl md:text-8xl lg:text-9xl font-extrabold leading-tight tracking-tighter text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">
                Log Smarter.<br />Analyze Better.
              </h1>
            </div>
            <div className="flex flex-col lg:flex-row items-center lg:items-start gap-8 lg:gap-16">
              <p className="text-lg lg:text-xl text-deepgreen/80 dark:text-offwhite/80 max-w-2xl leading-relaxed transition-colors duration-300">
                LogSage uses AI to structure, analyze, and visualize your system logs — faster and cleaner than ever.
              </p>
            </div>
          </div>
        </div>

        {/* Upload Arrow Button - Bottom Right */}
        <button
          onClick={() => {
            window.scrollTo({ top: window.innerHeight, behavior: 'smooth' })
          }}
          className={`fixed bottom-8 right-8 z-20 bg-olive dark:bg-gold text-offwhite dark:text-deepgreen px-6 py-4 rounded-full shadow-2xl hover:scale-110 transition-all duration-300 hover:shadow-olive/50 dark:hover:shadow-gold/50 flex items-center space-x-3 ${currentSection === 0 ? 'opacity-100' : 'opacity-0 pointer-events-none'}`}
          aria-label="Scroll to upload"
        >
          <span className="font-semibold text-sm">Scroll to Upload</span>
          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 14l-7 7m0 0l-7-7m7 7V3" />
          </svg>
        </button>
      </section>

      {/* Section 2: Upload Section */}
      <section className="relative h-screen flex items-center justify-center px-4 sm:px-6 lg:px-12 py-20 transition-colors duration-700 bg-gradient-to-br from-olive/15 via-olive/10 to-gold/10 dark:from-olive/25 dark:via-olive/20 dark:to-gold/15">
        <div className={`w-full max-w-4xl transition-all duration-500 delay-100 ${currentSection === 1 ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'}`}>
          <h2 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-center mb-6 text-deepgreen dark:text-offwhite font-heading">
            Ready to Get Started?
          </h2>
          <p className="text-xl sm:text-2xl text-center mb-10 text-deepgreen/70 dark:text-offwhite/70 leading-relaxed max-w-2xl mx-auto">
            Upload your log files and let our AI-powered analysis reveal insights you never knew existed.
          </p>
          <div className="flex justify-center">
            <button
              onClick={() => onNavigate('upload')}
              className="bg-olive text-offwhite font-bold text-lg py-4 px-12 rounded-full hover:bg-gold dark:bg-gold/80 dark:hover:bg-gold transition-all duration-300 transform hover:scale-105 shadow-xl hover:shadow-2xl"
            >
              Start Analyzing →
            </button>
          </div>
        </div>
      </section>
    </>
  )
}

export default Hero
