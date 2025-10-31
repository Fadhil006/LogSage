import React from 'react'

const Docs = () => {
  return (
    <main className="min-h-screen bg-background">
      <div className="max-w-screen-2xl mx-auto px-4 sm:px-6 lg:px-12 py-20">
        <div className="max-w-4xl mx-auto">
          <h1 className="text-6xl sm:text-7xl font-extrabold text-deepgreen mb-6 font-heading">
            Documentation
          </h1>
          <p className="text-xl text-deepgreen/70 mb-16">
            Everything you need to know to get started with LogSage
          </p>

          {/* Quick Start */}
          <section className="mb-16">
            <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10">
              <h2 className="text-3xl font-bold text-deepgreen mb-6 font-heading">Quick Start</h2>
              
              <div className="space-y-6">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading">1. Upload Your Logs</h3>
                  <p className="text-deepgreen/70 mb-3">
                    Click the "Upload Log" button or drag and drop your log file directly onto the upload zone.
                  </p>
                  <div className="bg-deepgreen/5 rounded-lg p-4 font-mono text-sm">
                    Supported formats: .log, .txt
                  </div>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading">2. View Analysis</h3>
                  <p className="text-deepgreen/70">
                    Once uploaded, LogSage automatically parses your logs and displays:
                  </p>
                  <ul className="list-disc list-inside text-deepgreen/70 mt-2 space-y-1 ml-4">
                    <li>Structured log entries with timestamps and severity levels</li>
                    <li>Detected anomalies and error patterns</li>
                    <li>AI-generated insights and recommendations</li>
                  </ul>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading">3. Filter & Explore</h3>
                  <p className="text-deepgreen/70">
                    Use the filter buttons to view specific log levels (ERROR, WARN, INFO) and drill down into issues.
                  </p>
                </div>
              </div>
            </div>
          </section>

          {/* Features Guide */}
          <section className="mb-16">
            <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10">
              <h2 className="text-3xl font-bold text-deepgreen mb-6 font-heading">Features Guide</h2>
              
              <div className="space-y-8">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading flex items-center">
                    <span className="w-8 h-8 bg-olive/10 rounded-lg flex items-center justify-center mr-3">
                      <svg className="w-5 h-5 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                      </svg>
                    </span>
                    AI Insights
                  </h3>
                  <p className="text-deepgreen/70">
                    LogSage uses Gemini AI to analyze your logs and provide natural language summaries. 
                    The AI identifies patterns, potential issues, and provides actionable recommendations 
                    in plain English.
                  </p>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading flex items-center">
                    <span className="w-8 h-8 bg-gold/10 rounded-lg flex items-center justify-center mr-3">
                      <svg className="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                      </svg>
                    </span>
                    Anomaly Detection
                  </h3>
                  <p className="text-deepgreen/70">
                    Powered by the Drain3 algorithm, LogSage automatically detects unusual patterns 
                    and anomalies in your logs. Anomalies are categorized by severity (High, Medium, Low) 
                    and displayed with context and occurrence counts.
                  </p>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading flex items-center">
                    <span className="w-8 h-8 bg-olive/10 rounded-lg flex items-center justify-center mr-3">
                      <svg className="w-5 h-5 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 10h16M4 14h16M4 18h16" />
                      </svg>
                    </span>
                    Log Parsing
                  </h3>
                  <p className="text-deepgreen/70">
                    Unstructured logs are automatically parsed and organized by timestamp, severity level, 
                    and message content. The parser handles various log formats and extracts key information 
                    without manual configuration.
                  </p>
                </div>
              </div>
            </div>
          </section>

          {/* Technical Details */}
          <section className="mb-16">
            <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10">
              <h2 className="text-3xl font-bold text-deepgreen mb-6 font-heading">Technical Details</h2>
              
              <div className="space-y-6">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading">Technology Stack</h3>
                  <div className="bg-deepgreen/5 rounded-lg p-6">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                      <div>
                        <span className="font-semibold text-deepgreen font-heading">Frontend:</span>
                        <p className="text-deepgreen/70">React + Vite + Tailwind CSS</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen font-heading">Backend:</span>
                        <p className="text-deepgreen/70">Python + Flask</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen font-heading">Log Processing:</span>
                        <p className="text-deepgreen/70">Drain3 Algorithm</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen font-heading">AI Engine:</span>
                        <p className="text-deepgreen/70">Google Gemini API</p>
                      </div>
                    </div>
                  </div>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading">API Reference</h3>
                  <p className="text-deepgreen/70 mb-4">
                    LogSage provides a RESTful API for programmatic access:
                  </p>
                  <div className="space-y-3">
                    <div className="bg-deepgreen/5 rounded-lg p-4">
                      <code className="text-olive font-mono text-sm">POST /api/upload</code>
                      <p className="text-deepgreen/70 text-sm mt-2">Upload and analyze log files</p>
                    </div>
                    <div className="bg-deepgreen/5 rounded-lg p-4">
                      <code className="text-olive font-mono text-sm">GET /api/logs</code>
                      <p className="text-deepgreen/70 text-sm mt-2">Retrieve parsed logs</p>
                    </div>
                    <div className="bg-deepgreen/5 rounded-lg p-4">
                      <code className="text-olive font-mono text-sm">GET /api/anomalies</code>
                      <p className="text-deepgreen/70 text-sm mt-2">Get detected anomalies</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </section>

          {/* FAQ */}
          <section>
            <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10">
              <h2 className="text-3xl font-bold text-deepgreen mb-6 font-heading">FAQ</h2>
              
              <div className="space-y-6">
                <div>
                  <h3 className="text-lg font-bold text-deepgreen mb-2 font-heading">
                    What file formats are supported?
                  </h3>
                  <p className="text-deepgreen/70">
                    LogSage currently supports .log and .txt files. We're working on adding support for 
                    JSON logs, syslog format, and other common log formats.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen mb-2 font-heading">
                    Is my data secure?
                  </h3>
                  <p className="text-deepgreen/70">
                    Yes! Your logs are processed locally and never stored on external servers. All analysis 
                    happens in your environment.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen mb-2 font-heading">
                    How does the AI analysis work?
                  </h3>
                  <p className="text-deepgreen/70">
                    LogSage uses the Drain3 algorithm to parse and structure logs, then sends summarized 
                    data to the Gemini AI for natural language insights. The AI doesn't see your raw logs, 
                    only patterns and statistics.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen mb-2 font-heading">
                    Can I use LogSage for production systems?
                  </h3>
                  <p className="text-deepgreen/70">
                    LogSage is currently in beta. While it's stable for analysis and troubleshooting, 
                    we recommend thorough testing before using it in critical production environments.
                  </p>
                </div>
              </div>
            </div>
          </section>
        </div>
      </div>
    </main>
  )
}

export default Docs
