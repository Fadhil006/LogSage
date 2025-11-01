import React, { useEffect, useState } from 'react'
import LogView from './LogView'
import AnomalyPanel from './AnomalyPanel'
import SummaryPanel from './SummaryPanel'
import apiService from '../services/api'

const Dashboard = ({ analysisData, onNavigate }) => {
  const [indexingStatus, setIndexingStatus] = useState({ is_indexing: false, progress: 0, total: 0, complete: false })

  // Scroll to top when dashboard is rendered with data
  useEffect(() => {
    if (analysisData) {
      window.scrollTo({ top: 0, behavior: 'smooth' })
      // Start polling for indexing status
      checkIndexingStatus()
    }
  }, [analysisData])

  const checkIndexingStatus = async () => {
    try {
      const status = await apiService.getIndexingStatus()
      setIndexingStatus(status)

      // Keep polling while indexing
      if (status.is_indexing) {
        setTimeout(checkIndexingStatus, 500) // Poll every 500ms
      } else if (status.complete) {
        // Auto-hide success message after 3 seconds
        setTimeout(() => {
          setIndexingStatus({ ...status, complete: false })
        }, 3000)
      }
    } catch (error) {
      console.error('Error checking indexing status:', error)
    }
  }

  // No default placeholder data - only show if data exists
  if (!analysisData) {
    return (
      <main className="min-h-screen bg-background transition-colors duration-300">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-12 py-12">
          <div className="flex items-center justify-between mb-12">
            <div>
              <h1 className="text-5xl sm:text-6xl font-bold mb-2 text-deepgreen font-heading transition-colors duration-300">Dashboard</h1>
              <p className="text-deepgreen/70 text-lg transition-colors duration-300">Real-time insights from your log data</p>
            </div>
            <button
              onClick={() => onNavigate('upload')}
              className="bg-olive text-offwhite font-bold px-8 py-3 rounded-full hover:bg-gold transition-all duration-300 transform hover:scale-105 shadow-lg flex items-center space-x-2"
            >
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
              </svg>
              <span>Upload File</span>
            </button>
          </div>

          <div className="flex flex-col items-center justify-center py-20">
            <svg className="w-24 h-24 text-deepgreen/20 mb-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
            <h2 className="text-2xl font-bold text-deepgreen mb-4">No logs uploaded yet</h2>
            <p className="text-deepgreen/70 text-center max-w-md">
              Upload a log file to see your analysis here
            </p>
          </div>
        </div>
      </main>
    )
  }

  const stats = analysisData.stats
  const anomalies = analysisData.anomalies || []
  const logs = analysisData.parsed_logs || []
  const aiSummary = analysisData.ai_summary || 'Analysis complete'

  return (
    <main className="min-h-screen bg-background transition-colors duration-300">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-12 py-12">
        <div className="flex items-start justify-between mb-12">
          <div>
            <div className="flex items-center space-x-3 mb-2">
              <h1 className="text-5xl sm:text-6xl font-bold text-deepgreen font-heading transition-colors duration-300">Dashboard</h1>
              {/* DLT Format Badge */}
              {analysisData.is_dlt && (
                <span className="px-4 py-2 bg-olive/10 text-olive border-2 border-olive/30 rounded-full text-sm font-bold uppercase tracking-wide">
                  DLT Format
                </span>
              )}
            </div>
            <p className="text-deepgreen/70 text-lg transition-colors duration-300">
              Real-time insights from your log data
              {analysisData.filename && ` • ${analysisData.filename}`}
            </p>
          </div>

          {/* ChromaDB Indexing Status Indicator */}
          {indexingStatus.is_indexing && (
            <div className="fixed top-24 right-8 z-50 bg-white/90 backdrop-blur-lg border-2 border-olive/30 rounded-2xl shadow-xl p-4 min-w-[280px]">
              <div className="flex items-center space-x-3 mb-2">
                <div className="relative">
                  <div className="w-5 h-5 border-3 border-olive border-t-transparent rounded-full animate-spin"></div>
                </div>
                <span className="text-deepgreen font-semibold text-sm">Indexing to ChromaDB...</span>
              </div>
              <div className="w-full bg-olive/10 rounded-full h-2 overflow-hidden">
                <div
                  className="bg-olive h-full transition-all duration-300 rounded-full"
                  style={{ width: `${(indexingStatus.progress / indexingStatus.total) * 100}%` }}
                ></div>
              </div>
              <p className="text-xs text-deepgreen/60 mt-2">
                {indexingStatus.progress} / {indexingStatus.total} clusters
              </p>
            </div>
          )}

          {indexingStatus.complete && !indexingStatus.is_indexing && (
            <div className="fixed top-24 right-8 z-50 bg-white/90 backdrop-blur-lg border-2 border-olive rounded-2xl shadow-xl p-4 min-w-[280px] animate-fadeInUp">
              <div className="flex items-center space-x-3">
                <svg className="w-6 h-6 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                <span className="text-deepgreen font-semibold text-sm">Indexing Complete!</span>
              </div>
              <p className="text-xs text-deepgreen/70 mt-2">
                {indexingStatus.total} clusters indexed successfully
              </p>
            </div>
          )}

          {analysisData.unparsed_logs && analysisData.unparsed_logs.count > 0 && (
            <div className="bg-gold/10 backdrop-blur rounded-[1.25rem] p-6 border-l-4 border-gold mb-6">
              <div className="flex items-start space-x-3">
                <svg className="w-6 h-6 text-gold mt-1 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                </svg>
                <div className="flex-1">
                  <h3 className="font-bold text-deepgreen mb-2">Unparsed Logs Detected ({analysisData.unparsed_logs.count} entries, {analysisData.unparsed_logs.percentage}%)</h3>
                  {analysisData.unparsed_logs.analysis && (
                    <div className="space-y-2 text-sm text-deepgreen/80">
                      <p><strong>Format:</strong> {analysisData.unparsed_logs.analysis.format_detected}</p>
                      <p><strong>Severity:</strong> <span className={`font-bold ${analysisData.unparsed_logs.analysis.severity === 'HIGH' ? 'text-red-600' : analysisData.unparsed_logs.analysis.severity === 'MEDIUM' ? 'text-orange-600' : 'text-green-600'}`}>{analysisData.unparsed_logs.analysis.severity}</span></p>
                      <p><strong>Summary:</strong> {analysisData.unparsed_logs.analysis.summary}</p>
                      {analysisData.unparsed_logs.analysis.handling_recommendation && (
                        <p><strong>Recommendation:</strong> {analysisData.unparsed_logs.analysis.handling_recommendation}</p>
                      )}
                    </div>
                  )}
                </div>
              </div>
            </div>
          )}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
          <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-6 border border-deepgreen/10 hover:shadow-lg transition-all duration-300">
            <div className="flex items-center justify-between mb-2">
              <h3 className="text-sm font-medium text-deepgreen/70 uppercase tracking-wide font-heading transition-colors duration-300">Total Logs</h3>
              <svg className="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
              </svg>
            </div>
            <p className="text-3xl font-bold text-deepgreen font-heading transition-colors duration-300">{stats.total_logs.toLocaleString()}</p>
          </div>

          <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-6 border border-deepgreen/10 hover:shadow-lg transition-all duration-300">
            <div className="flex items-center justify-between mb-2">
              <h3 className="text-sm font-medium text-deepgreen/70 uppercase tracking-wide font-heading transition-colors duration-300">Anomalies</h3>
              <svg className="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
            </div>
            <p className="text-3xl font-bold text-deepgreen font-heading transition-colors duration-300">{stats.anomaly_count}</p>
          </div>

          <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-6 border border-deepgreen/10 hover:shadow-lg transition-all duration-300">
            <div className="flex items-center justify-between mb-2">
              <h3 className="text-sm font-medium text-deepgreen/70 uppercase tracking-wide font-heading transition-colors duration-300">Health Score</h3>
              <svg className="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <p className="text-3xl font-bold text-deepgreen font-heading transition-colors duration-300">{stats.health_score}%</p>
          </div>
        </div>

        <div className="space-y-6">
          <SummaryPanel summary={aiSummary} />
          <AnomalyPanel anomalies={anomalies} totalLogs={stats.total_logs} />
          <LogView logs={logs} />
        </div>

        {/* Upload New File Button at the bottom */}
        <div className="mt-12 flex justify-center">
          <button
            onClick={() => {
              window.scrollTo({ top: 0, behavior: 'smooth' })
              onNavigate('upload')
            }}
            className="bg-olive text-offwhite font-bold text-lg px-12 py-4 rounded-full hover:bg-gold transition-all duration-300 transform hover:scale-105 shadow-xl flex items-center space-x-3"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
            </svg>
            <span>Upload New File</span>
          </button>
        </div>
      </div>
    </main>
  )
}

export default Dashboard