import React from 'react'

const Hero = ({ onNavigate, apiStatus }) => {
  return (
    <main className="mt-20 lg:mt-32 px-4 sm:px-6 lg:px-12">
      {/* API Status Banner */}
      {apiStatus && (
        <div className={`mb-6 px-6 py-3 rounded-full border ${
          apiStatus.connected 
            ? 'bg-green-50 border-green-200 text-green-700' 
            : 'bg-yellow-50 border-yellow-200 text-yellow-700'
        } flex items-center justify-center space-x-2 text-sm font-medium`}>
          <div className={`w-2 h-2 rounded-full ${apiStatus.connected ? 'bg-green-500' : 'bg-yellow-500'} animate-pulse`}></div>
          <span>
            {apiStatus.connected 
              ? `Backend Connected ${apiStatus.geminiConfigured ? '• Gemini AI Ready' : '• Configure Gemini API Key'}` 
              : 'Backend Disconnected - Start API server on port 8000'}
          </span>
        </div>
      )}
      
      {/* Hero Section */}
      <div className="border-t border-b border-deepgreen/10 py-12 lg:py-24">
        <div className="grid grid-cols-1 lg:grid-cols-2 items-center gap-12">
          <div className="lg:col-span-1">
            <h1 className="text-6xl sm:text-7xl md:text-8xl lg:text-9xl font-extrabold leading-tight tracking-tighter text-deepgreen font-heading">
              Log Smarter. Analyze Better.
            </h1>
          </div>
          <div className="lg:justify-self-start">
            <p className="text-lg text-deepgreen/80 max-w-md leading-relaxed">
              LogSage uses AI to structure, analyze, and visualize your system logs — faster and cleaner than ever.
            </p>
            <button 
              onClick={() => onNavigate('upload')}
              className="mt-8 bg-olive text-offwhite font-bold py-4 px-8 rounded-full hover:bg-gold transition-all duration-300 transform hover:scale-105 shadow-lg inline-flex items-center space-x-2"
            >
              <span>Get Started</span>
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7l5 5m0 0l-5 5m5-5H6" />
              </svg>
            </button>
          </div>
        </div>
      </div>

      {/* Features Section */}
      <div className="mt-16 lg:mt-24 pb-20">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          {/* Left Column - Features */}
          <div className="lg:col-span-3 flex flex-col justify-start space-y-4">
            <div className="p-6 border border-deepgreen/10 rounded-[1.25rem] bg-white/50 backdrop-blur hover:shadow-lg transition-all duration-300 hover:border-olive/30">
              <div className="w-12 h-12 bg-olive/10 rounded-xl flex items-center justify-center mb-4">
                <svg className="w-6 h-6 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                </svg>
              </div>
              <h2 className="text-2xl font-bold text-deepgreen font-heading mb-2">AI-Guided Log Structuring</h2>
              <p className="text-deepgreen/70">Automatically parse and organize unstructured logs with intelligent pattern recognition.</p>
            </div>
            
            <div className="p-6 border border-deepgreen/10 rounded-[1.25rem] bg-white/50 backdrop-blur hover:shadow-lg transition-all duration-300 hover:border-olive/30">
              <div className="w-12 h-12 bg-gold/10 rounded-xl flex items-center justify-center mb-4">
                <svg className="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                </svg>
              </div>
              <h2 className="text-2xl font-bold text-deepgreen font-heading mb-2">Adaptive Anomaly Detection</h2>
              <p className="text-deepgreen/70">Real-time detection of unusual patterns and potential issues in your system.</p>
            </div>
            
            <div className="p-6 border border-deepgreen/10 rounded-[1.25rem] bg-white/50 backdrop-blur hover:shadow-lg transition-all duration-300 hover:border-olive/30">
              <div className="w-12 h-12 bg-olive/10 rounded-xl flex items-center justify-center mb-4">
                <svg className="w-6 h-6 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 12l3-3 3 3 4-4M8 21l4-4 4 4M3 4h18M4 4h16v12a1 1 0 01-1 1H5a1 1 0 01-1-1V4z" />
                </svg>
              </div>
              <h2 className="text-2xl font-bold text-deepgreen font-heading mb-2">Visual Insights That Evolve</h2>
              <p className="text-deepgreen/70">Beautiful, intuitive dashboards that adapt to your log data patterns.</p>
            </div>
          </div>

          {/* Center Column - Main Image */}
          <div className="lg:col-span-6">
            <div className="rounded-[1.25rem] w-full h-full bg-linear-to-br from-olive/20 to-gold/20 min-h-[400px] flex items-center justify-center border border-deepgreen/10 overflow-hidden">
              <div className="text-center p-12">
                <div className="w-32 h-32 mx-auto mb-6 bg-olive/10 rounded-full flex items-center justify-center">
                  <svg className="w-16 h-16 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                  </svg>
                </div>
                <h3 className="text-3xl font-bold text-deepgreen mb-3 font-heading">Intelligent Log Analysis</h3>
                <p className="text-deepgreen/70 max-w-md mx-auto">Transform raw log data into actionable insights with the power of AI</p>
              </div>
            </div>
          </div>

          {/* Right Column - Secondary Image */}
          <div className="lg:col-span-3 flex flex-col justify-end items-end space-y-8">
            <div className="rounded-[1.25rem] w-full h-64 bg-linear-to-br from-gold/20 to-olive/20 flex items-center justify-center border border-deepgreen/10">
              <div className="text-center p-6">
                <div className="w-16 h-16 mx-auto mb-4 bg-gold/10 rounded-xl flex items-center justify-center">
                  <svg className="w-8 h-8 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                  </svg>
                </div>
                <h4 className="text-xl font-bold text-deepgreen font-heading">Lightning Fast</h4>
                <p className="text-sm text-deepgreen/70 mt-2">Process thousands of logs in seconds</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  )
}

export default Hero
