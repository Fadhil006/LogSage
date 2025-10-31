import React from 'react'

const Docs = () => {
  return (
    <main className="min-h-screen bg-background dark:bg-deepgreen transition-colors duration-300">
      <div className="max-w-screen-2xl mx-auto px-4 sm:px-6 lg:px-12 py-20">
        <div className="max-w-4xl mx-auto">
          <h1 className="text-6xl sm:text-7xl font-extrabold text-deepgreen dark:text-offwhite mb-6 font-heading transition-colors duration-300">
            Documentation
          </h1>
          <p className="text-xl text-deepgreen/70 dark:text-offwhite/70 mb-16 transition-colors duration-300">
            Everything you need to know to get started with LogSage
          </p>

          {/* Quick Start */}
          <section className="mb-16">
            <div className="bg-white/60 dark:bg-olive/20 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 dark:border-gold/20 transition-colors duration-300">
              <h2 className="text-3xl font-bold text-deepgreen dark:text-offwhite mb-6 font-heading transition-colors duration-300">Quick Start</h2>

              <div className="space-y-6">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen dark:text-offwhite mb-3 font-heading transition-colors duration-300">1. Upload Your Logs</h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 mb-3 transition-colors duration-300">
                    Navigate to the upload section and drag & drop your log file, or click "Browse Files" to select a file from your system.
                  </p>
                  <div className="bg-deepgreen/5 dark:bg-gold/10 rounded-lg p-4 font-mono text-sm text-deepgreen dark:text-offwhite transition-colors duration-300">
                    Supported formats: .log, .txt
                  </div>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen dark:text-offwhite mb-3 font-heading transition-colors duration-300">2. Automatic Analysis</h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    LogSage uses Drain3 algorithm to automatically parse and cluster your logs, identifying:
                  </p>
                  <ul className="list-disc list-inside text-deepgreen/70 dark:text-offwhite/70 mt-2 space-y-1 ml-4 transition-colors duration-300">
                    <li>Log patterns and templates</li>
                    <li>Anomalies and rare events</li>
                    <li>Error frequencies and trends</li>
                    <li>System health metrics</li>
                  </ul>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen dark:text-offwhite mb-3 font-heading transition-colors duration-300">3. View Dashboard</h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    Access your analysis results in the Dashboard with stats cards, anomaly panels, and parsed log views. Use filters to focus on specific log levels.
                  </p>
                </div>
              </div>
            </div>
          </section>

          {/* Features Guide */}
          <section className="mb-16">
            <div className="bg-white/60 dark:bg-olive/20 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 dark:border-gold/20 transition-colors duration-300">
              <h2 className="text-3xl font-bold text-deepgreen dark:text-offwhite mb-6 font-heading transition-colors duration-300">Features Guide</h2>

              <div className="space-y-8">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen dark:text-offwhite mb-3 font-heading flex items-center transition-colors duration-300">
                    <span className="w-8 h-8 bg-olive/10 dark:bg-gold/20 rounded-lg flex items-center justify-center mr-3 transition-colors duration-300">
                      <svg className="w-5 h-5 text-olive dark:text-gold transition-colors duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                      </svg>
                    </span>
                    AI-Powered Insights
                  </h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    Click the lightbulb icon on any log pattern to get Gemini AI analysis. The AI provides natural language explanations, identifies root causes, and suggests solutions - all cached for instant access.
                  </p>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen dark:text-offwhite mb-3 font-heading flex items-center transition-colors duration-300">
                    <span className="w-8 h-8 bg-gold/10 dark:bg-gold/20 rounded-lg flex items-center justify-center mr-3 transition-colors duration-300">
                      <svg className="w-5 h-5 text-gold transition-colors duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                      </svg>
                    </span>
                    Smart Anomaly Detection
                  </h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    Drain3 algorithm automatically identifies rare events and unusual patterns. Anomalies are ranked by severity and frequency, helping you focus on the most critical issues first.
                  </p>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen dark:text-offwhite mb-3 font-heading flex items-center transition-colors duration-300">
                    <span className="w-8 h-8 bg-olive/10 dark:bg-gold/20 rounded-lg flex items-center justify-center mr-3 transition-colors duration-300">
                      <svg className="w-5 h-5 text-olive dark:text-gold transition-colors duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 10h16M4 14h16M4 18h16" />
                      </svg>
                    </span>
                    Intelligent Clustering
                  </h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    Logs are automatically grouped into templates and clusters, making it easy to identify patterns. No manual configuration or regex rules needed - just upload and analyze.
                  </p>
                </div>
              </div>
            </div>
          </section>

          {/* Technical Details */}
          <section className="mb-16">
            <div className="bg-white/60 dark:bg-olive/20 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 dark:border-gold/20 transition-colors duration-300">
              <h2 className="text-3xl font-bold text-deepgreen dark:text-offwhite mb-6 font-heading transition-colors duration-300">Technical Details</h2>

              <div className="space-y-6">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen dark:text-offwhite mb-3 font-heading transition-colors duration-300">Technology Stack</h3>
                  <div className="bg-deepgreen/5 dark:bg-gold/10 rounded-lg p-6 transition-colors duration-300">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                      <div>
                        <span className="font-semibold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">Frontend:</span>
                        <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">React 19 + Vite + Tailwind CSS v4</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">Backend:</span>
                        <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">Python + FastAPI + Uvicorn</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">Log Processing:</span>
                        <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">Drain3 Algorithm</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">AI Engine:</span>
                        <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">Google Gemini 1.5 Flash</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">Vector DB:</span>
                        <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">ChromaDB + Embeddings</p>
                      </div>
                    </div>
                  </div>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen dark:text-offwhite mb-3 font-heading transition-colors duration-300">API Endpoints</h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 mb-4 transition-colors duration-300">
                    Backend API running on http://localhost:8000
                  </p>
                  <div className="space-y-3">
                    <div className="bg-deepgreen/5 dark:bg-gold/10 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive dark:text-gold font-mono text-sm transition-colors duration-300">POST /api/upload</code>
                      <p className="text-deepgreen/70 dark:text-offwhite/70 text-sm mt-2 transition-colors duration-300">Upload and analyze log files (returns stats, anomalies, parsed logs)</p>
                    </div>
                    <div className="bg-deepgreen/5 dark:bg-gold/10 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive dark:text-gold font-mono text-sm transition-colors duration-300">POST /api/analyze-clusters</code>
                      <p className="text-deepgreen/70 dark:text-offwhite/70 text-sm mt-2 transition-colors duration-300">Generate AI insights for log clusters using Gemini</p>
                    </div>
                    <div className="bg-deepgreen/5 dark:bg-gold/10 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive dark:text-gold font-mono text-sm transition-colors duration-300">GET /api/health</code>
                      <p className="text-deepgreen/70 dark:text-offwhite/70 text-sm mt-2 transition-colors duration-300">Check API health and Gemini configuration status</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </section>

          {/* FAQ */}
          <section>
            <div className="bg-white/60 dark:bg-olive/20 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 dark:border-gold/20 transition-colors duration-300">
              <h2 className="text-3xl font-bold text-deepgreen dark:text-offwhite mb-6 font-heading transition-colors duration-300">FAQ</h2>

              <div className="space-y-6">
                <div>
                  <h3 className="text-lg font-bold text-deepgreen dark:text-offwhite mb-2 font-heading transition-colors duration-300">
                    What file formats are supported?
                  </h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    Currently supports .log and .txt files. The parser handles various formats automatically without needing regex configuration.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen dark:text-offwhite mb-2 font-heading transition-colors duration-300">
                    Do I need an API key?
                  </h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    A Google Gemini API key is required for AI-powered insights. However, basic log parsing and anomaly detection work without it. Get your free API key from Google AI Studio.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen dark:text-offwhite mb-2 font-heading transition-colors duration-300">
                    How does the AI analysis work?
                  </h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    Drain3 clusters your logs into patterns first. Only cluster metadata (not raw logs) is sent to Gemini for analysis. Results are cached in ChromaDB for instant retrieval.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen dark:text-offwhite mb-2 font-heading transition-colors duration-300">
                    Is my data private?
                  </h3>
                  <p className="text-deepgreen/70 dark:text-offwhite/70 transition-colors duration-300">
                    Yes! Processing happens locally. Only anonymized patterns and statistics are sent to Gemini for analysis - never your raw log data.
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
