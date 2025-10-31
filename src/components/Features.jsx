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
      description: "Advanced Drain3 algorithm automatically structures unstructured logs, intelligently detecting patterns and templates without manual configuration or rules."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
        </svg>
      ),
      title: "Smart Anomaly Detection",
      description: "Intelligent real-time anomaly detection identifies unusual patterns, errors, and suspicious activities instantly, enabling proactive system monitoring."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
        </svg>
      ),
      title: "Natural Language Insights",
      description: "Powered by Gemini AI, generate clear, human-readable summaries and actionable recommendations from complex log data effortlessly."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
        </svg>
      ),
      title: "Lightning Fast Processing",
      description: "Process thousands of log entries in seconds using highly optimized algorithms and efficient data structures for enterprise-scale performance."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 12l3-3 3 3 4-4M8 21l4-4 4 4M3 4h18M4 4h16v12a1 1 0 01-1 1H5a1 1 0 01-1-1V4z" />
        </svg>
      ),
      title: "Visual Analytics",
      description: "Comprehensive interactive dashboards and visualizations provide immediate insights into trends, patterns, and overall system health metrics."
    },
    {
      icon: (
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
        </svg>
      ),
      title: "Secure & Private",
      description: "Your log data remains on your infrastructure. All processing occurs locally with no external data storage, ensuring complete privacy and security."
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
