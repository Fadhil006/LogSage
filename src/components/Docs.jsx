import React from 'react'

const Docs = () => {
  return (
    <main className="min-h-screen bg-background transition-colors duration-300">
      <div className="max-w-screen-2xl mx-auto px-4 sm:px-6 lg:px-12 py-20">
        <div className="max-w-4xl mx-auto">
          <h1 className="text-6xl sm:text-7xl font-extrabold text-deepgreen mb-6 font-heading transition-colors duration-300">
            Documentation
          </h1>
          <p className="text-xl text-deepgreen/70 mb-16 transition-colors duration-300">
            Everything you need to know to get started with LogSage
          </p>

          {/* Quick Start */}
          <section className="mb-16">
            <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 transition-colors duration-300">
              <h2 className="text-3xl font-bold text-deepgreen mb-6 font-heading transition-colors duration-300">Quick Start</h2>

              <div className="space-y-6">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading transition-colors duration-300">1. Upload Your Logs</h3>
                  <p className="text-deepgreen/70 mb-3 transition-colors duration-300">
                    Navigate to the upload section and either drag & drop your log file or click "Browse Files" to select from your file system.
                  </p>
                  <div className="bg-deepgreen/5 rounded-lg p-4 font-mono text-sm text-deepgreen transition-colors duration-300">
                    Supported formats: .log, .txt
                  </div>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading transition-colors duration-300">2. Automatic Analysis</h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
                    LogSage leverages the Drain3 algorithm to automatically parse and cluster your logs, intelligently identifying:
                  </p>
                  <ul className="list-disc list-inside text-deepgreen/70 mt-2 space-y-1 ml-4 transition-colors duration-300">
                    <li>Log patterns and templates</li>
                    <li>Anomalies and rare events</li>
                    <li>Error frequencies and trends</li>
                    <li>System health metrics</li>
                  </ul>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading transition-colors duration-300">3. View Dashboard</h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
                    Access comprehensive analysis results through the Dashboard featuring statistics cards, anomaly panels, and parsed log views. Utilize filters to focus on specific log levels and patterns.
                  </p>
                </div>
              </div>
            </div>
          </section>

          {/* Features Guide */}
          <section className="mb-16">
            <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 transition-colors duration-300">
              <h2 className="text-3xl font-bold text-deepgreen mb-6 font-heading transition-colors duration-300">Features Guide</h2>

              <div className="space-y-8">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading flex items-center transition-colors duration-300">
                    <span className="w-8 h-8 bg-olive/10 rounded-lg flex items-center justify-center mr-3 transition-colors duration-300">
                      <svg className="w-5 h-5 text-olive transition-colors duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
                      </svg>
                    </span>
                    Root Cause Analysis
                  </h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
                    Click "Analyze Root Cause" on anomalies to trigger ML-powered RCA. Extracts exact code locations (file:line:function) using regex patterns, searches similar incidents in ChromaDB, and generates AI diagnosis with confidence scores.
                  </p>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading flex items-center transition-colors duration-300">
                    <span className="w-8 h-8 bg-gold/10 rounded-lg flex items-center justify-center mr-3 transition-colors duration-300">
                      <svg className="w-5 h-5 text-gold transition-colors duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                      </svg>
                    </span>
                    ML Anomaly Detection
                  </h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
                    Isolation Forest model analyzes 5 features: frequency, cluster size, template length, wildcard count, and error keywords. Hybrid approach combines ML predictions with heuristics (rare patterns, error keywords, small clusters) for maximum sensitivity.
                  </p>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading flex items-center transition-colors duration-300">
                    <span className="w-8 h-8 bg-olive/10 rounded-lg flex items-center justify-center mr-3 transition-colors duration-300">
                      <svg className="w-5 h-5 text-olive transition-colors duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 10h16M4 14h16M4 18h16" />
                      </svg>
                    </span>
                    Intelligent Clustering
                  </h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
                    Logs are automatically grouped into templates and clusters, making it easy to identify patterns. No manual configuration or regex rules needed - just upload and analyze.
                  </p>
                </div>
              </div>
            </div>
          </section>

          {/* Technical Details */}
          <section className="mb-16">
            <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 transition-colors duration-300">
              <h2 className="text-3xl font-bold text-deepgreen mb-6 font-heading transition-colors duration-300">Technical Details</h2>

              <div className="space-y-6">
                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading transition-colors duration-300">Technology Stack</h3>
                  <div className="bg-deepgreen/5 rounded-lg p-6 transition-colors duration-300">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                      <div>
                        <span className="font-semibold text-deepgreen font-heading transition-colors duration-300">Frontend:</span>
                        <p className="text-deepgreen/70 transition-colors duration-300">React 19 + Vite + Tailwind CSS v4</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen font-heading transition-colors duration-300">Backend:</span>
                        <p className="text-deepgreen/70 transition-colors duration-300">Python + FastAPI + Uvicorn</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen font-heading transition-colors duration-300">Log Processing:</span>
                        <p className="text-deepgreen/70 transition-colors duration-300">Drain3 Algorithm</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen font-heading transition-colors duration-300">AI Engine:</span>
                        <p className="text-deepgreen/70 transition-colors duration-300">Google Gemini 1.5 Flash</p>
                      </div>
                      <div>
                        <span className="font-semibold text-deepgreen font-heading transition-colors duration-300">Vector DB:</span>
                        <p className="text-deepgreen/70 transition-colors duration-300">ChromaDB + Embeddings</p>
                      </div>
                    </div>
                  </div>
                </div>

                <div>
                  <h3 className="text-xl font-bold text-deepgreen mb-3 font-heading transition-colors duration-300">API Endpoints</h3>
                  <p className="text-deepgreen/70 mb-4 transition-colors duration-300">
                    Backend API running on http://localhost:8000
                  </p>
                  <div className="space-y-3">
                    <div className="bg-deepgreen/5 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive font-mono text-sm transition-colors duration-300">POST /api/upload</code>
                      <p className="text-deepgreen/70 text-sm mt-2 transition-colors duration-300">Upload and parse logs with Drain3 + Isolation Forest anomaly detection (DLT format supported)</p>
                    </div>
                    <div className="bg-deepgreen/5 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive font-mono text-sm transition-colors duration-300">POST /api/analyze-rca</code>
                      <p className="text-deepgreen/70 text-sm mt-2 transition-colors duration-300">Root Cause Analysis with code location extraction, vector similarity search, and Gemini AI diagnosis</p>
                    </div>
                    <div className="bg-deepgreen/5 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive font-mono text-sm transition-colors duration-300">GET /api/rca-history</code>
                      <p className="text-deepgreen/70 text-sm mt-2 transition-colors duration-300">Retrieve historical RCA results from ChromaDB incident memory with pagination</p>
                    </div>
                    <div className="bg-deepgreen/5 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive font-mono text-sm transition-colors duration-300">POST /api/analyze-clusters</code>
                      <p className="text-deepgreen/70 text-sm mt-2 transition-colors duration-300">Generate AI insights for all log clusters using Gemini with ChromaDB caching</p>
                    </div>
                    <div className="bg-deepgreen/5 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive font-mono text-sm transition-colors duration-300">POST /api/insight/:cluster_id</code>
                      <p className="text-deepgreen/70 text-sm mt-2 transition-colors duration-300">Get AI insight for specific cluster (cached retrieval or on-demand generation)</p>
                    </div>
                    <div className="bg-deepgreen/5 rounded-lg p-4 transition-colors duration-300">
                      <code className="text-olive font-mono text-sm transition-colors duration-300">GET /api/health</code>
                      <p className="text-deepgreen/70 text-sm mt-2 transition-colors duration-300">Check API health, Gemini configuration, and ChromaDB status</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </section>

          {/* FAQ */}
          <section>
            <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 transition-colors duration-300">
              <h2 className="text-3xl font-bold text-deepgreen mb-6 font-heading transition-colors duration-300">FAQ</h2>

              <div className="space-y-6">
                <div>
                  <h3 className="text-lg font-bold text-deepgreen mb-2 font-heading transition-colors duration-300">
                    What file formats are supported?
                  </h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
                    Currently supports .log and .txt files. The parser handles various formats automatically without needing regex configuration.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen mb-2 font-heading transition-colors duration-300">
                    Do I need an API key?
                  </h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
                    A Google Gemini API key is required for AI-powered insights. However, basic log parsing and anomaly detection work without it. Get your free API key from Google AI Studio.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen mb-2 font-heading transition-colors duration-300">
                    How does the AI analysis work?
                  </h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
                    Drain3 clusters your logs into patterns first. Only cluster metadata (not raw logs) is sent to Gemini for analysis. Results are cached in ChromaDB for instant retrieval.
                  </p>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-deepgreen mb-2 font-heading transition-colors duration-300">
                    Is my data private?
                  </h3>
                  <p className="text-deepgreen/70 transition-colors duration-300">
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
