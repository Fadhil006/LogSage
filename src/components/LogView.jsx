import React, { useState } from 'react';

const LogView = ({ logs: apiLogs }) => {
  const [filter, setFilter] = useState('all');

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
    switch (level) {
      case 'ERROR': return 'text-red-600 bg-red-50';
      case 'WARN': return 'text-yellow-600 bg-yellow-50';
      case 'INFO': return 'text-blue-600 bg-blue-50';
      case 'DEBUG': return 'text-gray-600 bg-gray-50';
      default: return 'text-taupe bg-taupe/5';
    }
  };

  const filteredLogs = filter === 'all' ? logs : logs.filter(log => log.level === filter);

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
              className={`px-4 py-2 rounded-full text-sm font-medium transition-all duration-200 font-heading ${filter === level
                ? 'bg-olive text-offwhite shadow-md'
                : 'bg-white text-deepgreen hover:bg-deepgreen/5'
                }`}
            >
              {level.charAt(0).toUpperCase() + level.slice(1)}
            </button>
          ))}
        </div>
      </div>

      {/* Field Labels Header */}
      <div className="bg-olive/10 rounded-lg px-4 py-2 mb-3 flex items-center space-x-3 text-xs font-semibold text-deepgreen/70 font-heading uppercase tracking-wide">
        <span className="w-36">Timestamp</span>
        <span className="w-16">Level</span>
        {logs.some(log => log.source && log.source !== '-') && (
          <span className="w-24">Source</span>
        )}
        {logs.some(log => log.template) && (
          <span className="w-28">Template</span>
        )}
        {logs.some(log => log.ecu) && (
          <span className="w-20">ECU</span>
        )}
        {logs.some(log => log.app_id) && (
          <span className="w-20">App ID</span>
        )}
        <span className="flex-1">Message</span>
      </div>

      <div className="bg-deepgreen/5 rounded-[1.25rem] p-4 max-h-96 overflow-y-auto font-mono text-sm">
        {filteredLogs.map((log) => (
          <div key={log.id} className="mb-3 pb-3 border-b border-deepgreen/10 last:border-0 hover:bg-white/50 p-3 rounded-lg transition-colors duration-150">
            <div className="flex items-start space-x-3">
              {/* Timestamp */}
              <span className="text-deepgreen/60 text-xs whitespace-nowrap w-36 flex-shrink-0" title="Timestamp">
                {log.timestamp}
              </span>
              
              {/* Log Level */}
              <span className={`px-2 py-0.5 rounded-full text-xs font-semibold font-heading w-16 text-center flex-shrink-0 ${getLogLevelStyle(log.level)}`} title="Log Level">
                {log.level}
              </span>
              
              {/* Source (if available) */}
              {logs.some(l => l.source && l.source !== '-') && (
                <span className="text-deepgreen/70 text-xs w-24 flex-shrink-0 truncate" title={`Source: ${log.source || '-'}`}>
                  {log.source || '-'}
                </span>
              )}
              
              {/* Template (if available) */}
              {logs.some(l => l.template) && (
                <span className="px-2 py-0.5 rounded-full text-xs bg-olive/10 text-olive border border-olive/20 w-28 text-center flex-shrink-0" title={`Template: ${log.template || '-'}`}>
                  {log.template || '-'}
                </span>
              )}
              
              {/* ECU (for DLT logs) */}
              {logs.some(l => l.ecu) && log.ecu && (
                <span className="px-2 py-0.5 rounded-full text-xs font-semibold bg-olive/10 text-olive border border-olive/20 w-20 text-center flex-shrink-0" title="ECU">
                  {log.ecu}
                </span>
              )}
              
              {/* App ID (for DLT logs) */}
              {logs.some(l => l.app_id) && log.app_id && (
                <span className="px-2 py-0.5 rounded-full text-xs font-semibold bg-gold/10 text-gold border border-gold/20 w-20 text-center flex-shrink-0" title="Application ID">
                  {log.app_id}
                </span>
              )}
              
              {/* Message */}
              <span className="text-deepgreen flex-1 wrap-break-word" title="Log Message">
                {log.message}
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default LogView;
