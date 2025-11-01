import React from 'react'

const Features = () => {
  const features = [
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
        </svg>
      ),
      title: "AI-Powered Parsing",
      description: "Advanced Drain3 algorithm with DLT format support automatically structures logs, detecting patterns and templates without manual rules."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
        </svg>
      ),
      title: "ML Anomaly Detection",
      description: "Isolation Forest ML model with 5-feature analysis detects anomalies using frequency, cluster size, variability, and error patterns for precise identification."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
        </svg>
      ),
      title: "Root Cause Analysis",
      description: "Gemini-powered RCA with code location extraction pinpoints exact file:line:function causing errors, with ChromaDB caching for instant retrieval."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 7v10c0 2.21 3.582 4 8 4s8-1.79 8-4V7M4 7c0 2.21 3.582 4 8 4s8-1.79 8-4M4 7c0-2.21 3.582-4 8-4s8 1.79 8 4" />
        </svg>
      ),
      title: "Vector Memory (ChromaDB)",
      description: "Persistent incident memory stores RCA results with embeddings, enabling similar incident retrieval and historical learning for faster diagnosis."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
        </svg>
      ),
      title: "Multi-Factor Health Score",
      description: "Weighted scoring system analyzing critical errors (-50%), errors (-30%), anomalies (-15%), and warnings (-5%) for accurate system health assessment."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
        </svg>
      ),
      title: "Universal Log Format",
      description: "Supports DLT automotive logs, standard text logs, JSON logs, and syslog with auto-detection and normalization for seamless multi-format processing."
    }
  ]

  return (
    <main className="min-h-screen bg-background">
      <div className="max-w-screen-2xl mx-auto px-4 sm:px-6 lg:px-12 py-20">
        <div className="text-center mb-16">
          <h1 className="text-6xl sm:text-7xl font-extrabold text-deepgreen mb-6 font-heading">
            Features
          </h1>
          <p className="text-xl text-deepgreen/70 max-w-3xl mx-auto">
            Everything you need to transform chaotic logs into clear, actionable insights
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, index) => (
            <div
              key={index}
              className="bg-white/60 rounded-[1.25rem] p-8 border border-deepgreen/10 hover:shadow-xl hover:border-olive/30 transition-all duration-300 hover:scale-105"
            >
              <div className="w-16 h-16 bg-olive/10 rounded-xl flex items-center justify-center mb-6 text-olive">
                {feature.icon}
              </div>
              <h3 className="text-2xl font-bold text-deepgreen mb-4 font-heading">
                {feature.title}
              </h3>
              <p className="text-deepgreen/70 leading-relaxed">
                {feature.description}
              </p>
            </div>
          ))}
        </div>

        {/* How It Works Section */}
        <div className="mt-32">
          <h2 className="text-5xl font-bold text-deepgreen text-center mb-16 font-heading">
            How It Works
          </h2>
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="w-20 h-20 bg-olive text-offwhite rounded-full flex items-center justify-center text-3xl font-bold mx-auto mb-6 font-heading">
                1
              </div>
              <h3 className="text-2xl font-bold text-deepgreen mb-4 font-heading">Upload Logs</h3>
              <p className="text-deepgreen/70">
                Upload your log files through our intuitive interface. Supports standard .log and .txt formats for seamless integration.
              </p>
            </div>
            <div className="text-center">
              <div className="w-20 h-20 bg-gold text-offwhite rounded-full flex items-center justify-center text-3xl font-bold mx-auto mb-6 font-heading">
                2
              </div>
              <h3 className="text-2xl font-bold text-deepgreen mb-4 font-heading">AI Analysis</h3>
              <p className="text-deepgreen/70">
                Advanced AI processes your logs in real-time, intelligently detecting patterns, anomalies, and extracting actionable insights.
              </p>
            </div>
            <div className="text-center">
              <div className="w-20 h-20 bg-olive text-offwhite rounded-full flex items-center justify-center text-3xl font-bold mx-auto mb-6 font-heading">
                3
              </div>
              <h3 className="text-2xl font-bold text-deepgreen mb-4 font-heading">Get Insights</h3>
              <p className="text-deepgreen/70">
                Access structured logs, real-time anomaly alerts, and AI-powered recommendations through comprehensive dashboards instantly.
              </p>
            </div>
          </div>
        </div>
      </div>
    </main>
  )
}

export default Features
