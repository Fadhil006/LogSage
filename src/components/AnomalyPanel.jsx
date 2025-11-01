import React from 'react';

const AnomalyPanel = ({ anomalies: apiAnomalies }) => {
  // Default demo anomalies if none provided from API
  const defaultAnomalies = [
    {
      id: 1,
      severity: 'High',
      template: 'High Error Rate - 503 errors spiked in last 5 minutes',
      count: 127
    },
    {
      id: 2,
      severity: 'Medium',
      template: 'Unusual Log Pattern - Unexpected token sequence detected',
      count: 34
    },
    {
      id: 3,
      severity: 'Low',
      template: 'Memory Usage Alert - Gradual increase in memory consumption',
      count: 8
    },
  ];

  const anomalies = apiAnomalies && apiAnomalies.length > 0 ? apiAnomalies : defaultAnomalies;

  const getSeverityColor = (severity) => {
    const sev = severity?.toLowerCase() || '';
    switch (sev) {
      case 'high': return 'border-red-500 bg-red-50';
      case 'medium': return 'border-yellow-500 bg-yellow-50';
      case 'low': return 'border-blue-500 bg-blue-50';
      default: return 'border-taupe bg-taupe/5';
    }
  };

  return (
    <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 hover:shadow-lg transition-all duration-300">
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center">
          <div className="w-10 h-10 bg-red-100 rounded-xl flex items-center justify-center mr-4">
            <svg className="w-6 h-6 text-red-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
          </div>
          <h2 className="text-2xl font-bold text-deepgreen font-heading">Anomaly Detection</h2>
        </div>
        <span className="px-3 py-1 bg-red-100 text-red-600 text-sm font-semibold rounded-full">
          {anomalies.length} Active
        </span>
      </div>

      <div className="space-y-4">
        {anomalies.map((anomaly) => (
          <div
            key={anomaly.id}
            className={`rounded-[1.25rem] p-4 border-l-4 transition-all duration-200 hover:scale-[1.02] cursor-pointer ${getSeverityColor(anomaly.severity)}`}
          >
            <div className="flex justify-between items-start">
              <div className="flex-1">
                <div className="flex items-center gap-2 mb-1">
                  <span className="text-xs font-bold text-deepgreen/60 uppercase">{anomaly.severity}</span>
                  <span className="text-deepgreen/40">•</span>
                  <h3 className="font-semibold text-deepgreen font-heading">Pattern #{anomaly.id}</h3>
                </div>
                <p className="text-sm text-deepgreen/70 mb-2">{anomaly.template}</p>
                <div className="flex items-center space-x-4 text-xs text-deepgreen/60">
                  <span>{anomaly.count} occurrences</span>
                  {anomaly.frequency && (
                    <>
                      <span>•</span>
                      <span>{anomaly.frequency}% of logs</span>
                    </>
                  )}
                  {/* Show DLT metadata if available */}
                  {anomaly.ecus && anomaly.ecus.length > 0 && (
                    <>
                      <span>•</span>
                      <span className="font-semibold text-olive">ECUs: {anomaly.ecus.join(', ')}</span>
                    </>
                  )}
                  {anomaly.app_ids && anomaly.app_ids.length > 0 && (
                    <>
                      <span>•</span>
                      <span className="font-semibold text-gold">Apps: {anomaly.app_ids.join(', ')}</span>
                    </>
                  )}
                </div>
              </div>
              <button className="text-deepgreen hover:text-gold transition-colors">
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default AnomalyPanel;
