import React from 'react'
import LogView from './LogView'
import AnomalyPanel from './AnomalyPanel'
import SummaryPanel from './SummaryPanel'

const Dashboard = ({ analysisData }) => {
  const stats = analysisData?.stats || {
    total_logs: 1247,
    anomaly_count: 23,
    health_score: 94
  }
  
  const anomalies = analysisData?.anomalies || []
  const logs = analysisData?.parsed_logs || []
  const aiSummary = analysisData?.ai_summary || 'Click on the 💡 icons in logs below to get AI-powered insights for specific patterns'
  
  return (
    <main className="min-h-screen bg-background dark:bg-deepgreen transition-colors duration-300">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-12 py-12">
        <h1 className="text-5xl sm:text-6xl font-bold mb-2 text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">Dashboard</h1>
        <p className="text-deepgreen/70 dark:text-offwhite/70 mb-12 text-lg transition-colors duration-300">Real-time insights from your log data</p>
        
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
          <div className="bg-white/60 dark:bg-olive/20 backdrop-blur rounded-[1.25rem] p-6 border border-deepgreen/10 dark:border-gold/20 hover:shadow-lg transition-all duration-300">
            <div className="flex items-center justify-between mb-2">
              <h3 className="text-sm font-medium text-deepgreen/70 dark:text-offwhite/70 uppercase tracking-wide font-heading transition-colors duration-300">Total Logs</h3>
              <svg className="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
              </svg>
            </div>
            <p className="text-3xl font-bold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">{stats.total_logs.toLocaleString()}</p>
          </div>
          
          <div className="bg-white/60 dark:bg-olive/20 backdrop-blur rounded-[1.25rem] p-6 border border-deepgreen/10 dark:border-gold/20 hover:shadow-lg transition-all duration-300">
            <div className="flex items-center justify-between mb-2">
              <h3 className="text-sm font-medium text-deepgreen/70 dark:text-offwhite/70 uppercase tracking-wide font-heading transition-colors duration-300">Anomalies</h3>
              <svg className="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
            </div>
            <p className="text-3xl font-bold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">{stats.anomaly_count}</p>
          </div>
          
          <div className="bg-white/60 dark:bg-olive/20 backdrop-blur rounded-[1.25rem] p-6 border border-deepgreen/10 dark:border-gold/20 hover:shadow-lg transition-all duration-300">
            <div className="flex items-center justify-between mb-2">
              <h3 className="text-sm font-medium text-deepgreen/70 dark:text-offwhite/70 uppercase tracking-wide font-heading transition-colors duration-300">Health Score</h3>
              <svg className="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <p className="text-3xl font-bold text-deepgreen dark:text-offwhite font-heading transition-colors duration-300">{stats.health_score}%</p>
          </div>
        </div>

        <div className="space-y-6">
          <SummaryPanel summary={aiSummary} />
          <AnomalyPanel anomalies={anomalies} />
          <LogView logs={logs} />
        </div>
      </div>
    </main>
  )
}

export default Dashboard