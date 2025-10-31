import React, { useState } from 'react';

const LogView = ({ logs: apiLogs }) => {
  const [filter, setFilter] = useState('all');
  const [insightLoading, setInsightLoading] = useState(false);
  const [insight, setInsight] = useState(null);
  const [showInsightModal, setShowInsightModal] = useState(false);
  
  // Default demo logs if none provided from API
  const defaultLogs = [
    { id: 1, timestamp: '2025-10-31 12:00:00', level: 'INFO', message: 'User authentication successful - user_id: 12847' },
    { id: 2, timestamp: '2025-10-31 12:00:01', level: 'WARN', message: 'High memory usage detected - current: 89% threshold: 85%' },
    { id: 3, timestamp: '2025-10-31 12:00:02', level: 'ERROR', message: 'Database connection failed - timeout after 30s' },
    { id: 4, timestamp: '2025-10-31 12:00:03', level: 'INFO', message: 'API request processed - endpoint: /api/v1/users - status: 200' },
    { id: 5, timestamp: '2025-10-31 12:00:04', level: 'DEBUG', message: 'Cache hit - key: user_session_12847' },
    { id: 6, timestamp: '2025-10-31 12:00:05', level: 'ERROR', message: 'Failed to send email notification - SMTP timeout' },
  ];
  
  const logs = apiLogs && apiLogs.length > 0 ? apiLogs : defaultLogs;

  const getLogLevelStyle = (level) => {
    switch(level) {
      case 'ERROR': return 'text-red-600 bg-red-50';
      case 'WARN': return 'text-yellow-600 bg-yellow-50';
      case 'INFO': return 'text-blue-600 bg-blue-50';
      case 'DEBUG': return 'text-gray-600 bg-gray-50';
      default: return 'text-taupe bg-taupe/5';
    }
  };

  const filteredLogs = filter === 'all' ? logs : logs.filter(log => log.level === filter);

  const fetchInsight = async (clusterId) => {
    if (!clusterId) {
      alert('No cluster ID available for this log');
      return;
    }

    setInsightLoading(true);
    setShowInsightModal(true);
    setInsight(null);

    try {
      const response = await fetch(`http://localhost:8000/api/cluster/${clusterId}/insight`);
      const data = await response.json();

      if (data.success) {
        setInsight({
          explanation: data.insight.natural_language_explanation || data.insight.explanation,
          fix: data.insight.suggested_fix || data.insight.fix,
          log_samples: data.insight.log_samples || [],
          cached: data.cached
        });
      } else {
        setInsight({
          explanation: 'No AI insight available for this log pattern yet.',
          fix: 'This cluster may not have been analyzed. Please try again.',
        });
      }
    } catch {
      setInsight({
        explanation: 'Failed to fetch AI insight. Please check the backend connection.',
        fix: 'Ensure the backend server is running and try again.',
      });
    } finally {
      setInsightLoading(false);
    }
  };

  const closeModal = () => {
    setShowInsightModal(false);
    setInsight(null);
  };

  return (
    <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 hover:shadow-lg transition-all duration-300">
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center">
          <div className="w-10 h-10 bg-olive/10 rounded-xl flex items-center justify-center mr-4">
            <svg className="w-6 h-6 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 10h16M4 14h16M4 18h16" />
            </svg>
          </div>
          <h2 className="text-2xl font-bold text-deepgreen font-heading">Parsed Logs</h2>
        </div>
        <div className="flex space-x-2">
          {['all', 'ERROR', 'WARN', 'INFO'].map((level) => (
            <button
              key={level}
              onClick={() => setFilter(level)}
              className={`px-4 py-2 rounded-full text-sm font-medium transition-all duration-200 font-heading ${
                filter === level 
                  ? 'bg-olive text-offwhite shadow-md' 
                  : 'bg-white text-deepgreen hover:bg-deepgreen/5'
              }`}
            >
              {level.charAt(0).toUpperCase() + level.slice(1)}
            </button>
          ))}
        </div>
      </div>
      
      <div className="bg-deepgreen/5 rounded-[1.25rem] p-4 max-h-96 overflow-y-auto font-mono text-sm">
        {filteredLogs.map((log) => (
          <div key={log.id} className="mb-3 pb-3 border-b border-deepgreen/10 last:border-0 hover:bg-white/50 p-2 rounded-lg transition-colors duration-150">
            <div className="flex items-start space-x-3">
              <span className="text-deepgreen/60 text-xs whitespace-nowrap">{log.timestamp}</span>
              <span className={`px-2 py-0.5 rounded-full text-xs font-semibold font-heading ${getLogLevelStyle(log.level)}`}>
                {log.level}
              </span>
              <span className="text-deepgreen flex-1">{log.message}</span>
              {log.cluster_id && (
                <button
                  onClick={() => fetchInsight(log.cluster_id)}
                  className="ml-2 text-gold hover:text-olive transition-colors duration-200 shrink-0"
                  title="Get AI Insight"
                >
                  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                  </svg>
                </button>
              )}
            </div>
          </div>
        ))}
      </div>

      {/* AI Insight Modal */}
      {showInsightModal && (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4" onClick={closeModal}>
          <div className="bg-white rounded-[1.25rem] max-w-2xl w-full p-8 shadow-2xl" onClick={(e) => e.stopPropagation()}>
            <div className="flex items-center justify-between mb-6">
              <div className="flex items-center">
                <div className="w-10 h-10 bg-gold/10 rounded-xl flex items-center justify-center mr-4">
                  <svg className="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                  </svg>
                </div>
                <h3 className="text-2xl font-bold text-deepgreen font-heading">AI Insight</h3>
              </div>
              <button onClick={closeModal} className="text-deepgreen/60 hover:text-deepgreen transition-colors">
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>

            {insightLoading ? (
              <div className="flex flex-col items-center justify-center py-12 space-y-4">
                <div className="relative">
                  <div className="animate-spin rounded-full h-16 w-16 border-4 border-olive/30 border-t-olive"></div>
                  <div className="absolute inset-0 animate-spin rounded-full h-16 w-16 border-4 border-gold/20 border-b-gold" style={{ animationDirection: 'reverse', animationDuration: '1.5s' }}></div>
                </div>
                <div className="text-center">
                  <p className="text-deepgreen font-semibold">Analyzing with Gemini AI...</p>
                  <p className="text-deepgreen/60 text-sm mt-1">Generating natural language insights</p>
                </div>
              </div>
            ) : insight ? (
              <div className="space-y-6">
                {insight.cached && (
                  <div className="bg-olive/10 border border-olive/30 rounded-lg p-3 flex items-center space-x-2">
                    <svg className="w-5 h-5 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                    </svg>
                    <span className="text-sm text-deepgreen font-semibold">Cached insight (instant)</span>
                  </div>
                )}
                <div>
                  <h4 className="text-lg font-semibold text-olive mb-2 font-heading">Explanation</h4>
                  <p className="text-deepgreen/80 leading-relaxed">{insight.explanation}</p>
                </div>
                <div>
                  <h4 className="text-lg font-semibold text-gold mb-2 font-heading">Suggested Fix</h4>
                  <p className="text-deepgreen/80 leading-relaxed">{insight.fix}</p>
                </div>
                {insight.log_samples && insight.log_samples.length > 0 && (
                  <div>
                    <h4 className="text-lg font-semibold text-deepgreen mb-2 font-heading">Sample Logs</h4>
                    <div className="bg-deepgreen/5 rounded-lg p-4 font-mono text-xs space-y-1">
                      {insight.log_samples.slice(0, 3).map((sample, idx) => (
                        <div key={idx} className="text-deepgreen/70">{sample}</div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            ) : null}
          </div>
        </div>
      )}
    </div>
  );
};

export default LogView;
