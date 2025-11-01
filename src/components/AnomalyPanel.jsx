import React, { useState } from 'react';
import ApiService from '../services/api';

const AnomalyPanel = ({ anomalies: apiAnomalies, totalLogs = 1000 }) => {
  const [rcaResults, setRcaResults] = useState({});
  const [loadingRCA, setLoadingRCA] = useState({});
  const [expandedAnomaly, setExpandedAnomaly] = useState(null);
  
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

  const getConfidenceBadge = (score) => {
    if (score >= 0.85) return { text: 'High Confidence', color: 'bg-green-100 text-green-700' };
    if (score >= 0.6) return { text: 'Medium Confidence', color: 'bg-yellow-100 text-yellow-700' };
    return { text: 'Low Confidence', color: 'bg-red-100 text-red-700' };
  };

  const handleAnalyzeRCA = async (anomaly) => {
    const anomalyId = anomaly.id;
    
    // Don't make API call if already analyzed - just toggle expand
    if (rcaResults[anomalyId]) {
      setExpandedAnomaly(expandedAnomaly === anomalyId ? null : anomalyId);
      return;
    }

    // Start RCA analysis - expand immediately and show loading
    setLoadingRCA({ ...loadingRCA, [anomalyId]: true });
    setExpandedAnomaly(anomalyId);

    try {
      // Prepare RCA request data - send template as log samples for code location extraction
      const rcaRequest = {
        cluster_id: String(anomalyId),
        template: String(anomaly.template || ''),
        log_samples: [String(anomaly.template || '')], // Send template as representative sample
        cluster_size: Number(anomaly.count) || 1,
        frequency: Number(anomaly.frequency ? anomaly.frequency / 100 : anomaly.count / totalLogs) || 0.01,
        time_delta: null,
        message_length: Number(anomaly.template?.length || 0),
        error_density: 0.0
      };

      console.log('🔍 Starting RCA for anomaly:', anomalyId, rcaRequest);
      const response = await ApiService.performRCA(rcaRequest);
      
      console.log('✅ RCA completed:', response);
      setRcaResults({ ...rcaResults, [anomalyId]: response.rca });
    } catch (error) {
      console.error('❌ RCA failed:', error);
      setRcaResults({ 
        ...rcaResults, 
        [anomalyId]: { 
          root_cause: 'RCA Analysis Failed', 
          explanation: error.message,
          confidence_score: 0,
          severity: 'UNKNOWN'
        } 
      });
    } finally {
      setLoadingRCA({ ...loadingRCA, [anomalyId]: false });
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
        {anomalies.map((anomaly) => {
          const rca = rcaResults[anomaly.id];
          const isExpanded = expandedAnomaly === anomaly.id;
          const isLoading = loadingRCA[anomaly.id];
          const confidenceBadge = rca ? getConfidenceBadge(rca.confidence_score) : null;

          return (
            <div
              key={anomaly.id}
              className={`rounded-[1.25rem] p-4 border-l-4 transition-all duration-200 ${getSeverityColor(anomaly.severity)} ${isExpanded ? 'ring-2 ring-deepgreen/20' : ''}`}
            >
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-1">
                    <span className="text-xs font-bold text-deepgreen/60 uppercase">{anomaly.severity}</span>
                    <span className="text-deepgreen/40">•</span>
                    <h3 className="font-semibold text-deepgreen font-heading">Pattern #{anomaly.id}</h3>
                  </div>
                  <p className="text-sm text-deepgreen/70 mb-2">{anomaly.template}</p>
                  <div className="flex items-center space-x-4 text-xs text-deepgreen/60 mb-3">
                    <span>{anomaly.count} occurrences</span>
                    {anomaly.frequency && (
                      <>
                        <span>•</span>
                        <span>{anomaly.frequency}% of logs</span>
                      </>
                    )}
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

                  {/* RCA Button */}
                  <button
                    onClick={() => handleAnalyzeRCA(anomaly)}
                    disabled={isLoading}
                    className="px-4 py-2 bg-deepgreen hover:bg-olive text-offwhite font-heading font-semibold rounded transition-all duration-200 cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    {rca ? 'View Analysis' : 'Analyze Root Cause'}
                  </button>

                  {/* Loading Screen */}
                  {isExpanded && isLoading && (
                    <div className="mt-4 p-8 bg-offwhite rounded border border-taupe/20 flex flex-col items-center justify-center">
                      <div className="w-12 h-12 border-4 border-taupe/20 border-t-deepgreen rounded-full animate-spin mb-4"></div>
                      <p className="text-olive font-heading font-medium">Analyzing root cause...</p>
                      <p className="text-taupe text-sm mt-1">This may take a few moments</p>
                    </div>
                  )}

                  {/* RCA Results */}
                  {isExpanded && rca && !isLoading && (
                    <div className="mt-4 p-6 bg-offwhite rounded border border-deepgreen/20">
                      <div className="flex items-center justify-between mb-4 pb-3 border-b border-taupe/20">
                        <h4 className="text-olive font-heading font-bold text-lg">Root Cause Analysis</h4>
                        {confidenceBadge && (
                          <span className={`px-3 py-1 text-xs font-heading font-semibold rounded ${confidenceBadge.color}`}>
                            {confidenceBadge.text}
                          </span>
                        )}
                      </div>

                      {/* Root Cause */}
                      <div className="mb-4">
                        <p className="text-xs font-heading font-bold text-taupe uppercase tracking-wide mb-2">Root Cause</p>
                        <p className="text-olive font-medium leading-relaxed">{rca.root_cause}</p>
                      </div>

                      {/* Explanation */}
                      <div className="mb-4">
                        <p className="text-xs font-heading font-bold text-taupe uppercase tracking-wide mb-2">Explanation</p>
                        <p className="text-olive/80 leading-relaxed">{rca.explanation}</p>
                      </div>

                      {/* Recommended Action */}
                      {rca.recommended_action && (
                        <div className="mb-4 p-3 bg-gold/10 rounded border border-gold/20">
                          <p className="text-xs font-heading font-bold text-gold uppercase tracking-wide mb-2">Recommended Action</p>
                          <p className="text-olive">{rca.recommended_action}</p>
                        </div>
                      )}

                      {/* Code Location */}
                      {rca.code_location && (
                        <div className="mb-4 p-4 bg-deepgreen/5 rounded border border-deepgreen/20">
                          <p className="text-xs font-heading font-bold text-deepgreen uppercase tracking-wide mb-3">Code Location</p>
                          {rca.code_location.file && (
                            <div className="space-y-2">
                              <div className="flex items-start gap-3">
                                <span className="text-xs font-heading font-semibold text-taupe min-w-[60px]">File</span>
                                <code className="text-sm text-olive font-mono bg-white px-3 py-1 rounded border border-taupe/20 flex-1">
                                  {rca.code_location.file}
                                </code>
                              </div>
                              {rca.code_location.line && (
                                <div className="flex items-center gap-3">
                                  <span className="text-xs font-heading font-semibold text-taupe min-w-[60px]">Line</span>
                                  <code className="text-sm text-olive font-mono bg-white px-3 py-1 rounded border border-taupe/20">
                                    {rca.code_location.line}
                                  </code>
                                </div>
                              )}
                              {rca.code_location.function && (
                                <div className="flex items-center gap-3">
                                  <span className="text-xs font-heading font-semibold text-taupe min-w-[60px]">Function</span>
                                  <code className="text-sm text-olive font-mono bg-white px-3 py-1 rounded border border-taupe/20">
                                    {rca.code_location.function}
                                  </code>
                                </div>
                              )}
                              {rca.code_location.description && (
                                <div className="mt-2 pt-2 border-t border-deepgreen/20">
                                  <p className="text-sm text-olive/70">{rca.code_location.description}</p>
                                </div>
                              )}
                            </div>
                          )}
                        </div>
                      )}

                      {/* Technical Details */}
                      {rca.technical_details && (
                        <div className="mb-4">
                          <p className="text-xs font-heading font-bold text-taupe uppercase tracking-wide mb-2">Technical Details</p>
                          <p className="text-sm text-olive/70 font-mono bg-white p-3 rounded border border-taupe/20">{rca.technical_details}</p>
                        </div>
                      )}

                      {/* Metrics */}
                      <div className="grid grid-cols-2 gap-4 mt-4 pt-4 border-t border-taupe/20">
                        <div>
                          <span className="text-xs font-heading text-taupe uppercase tracking-wide">Confidence</span>
                          <p className="text-2xl font-heading font-bold text-deepgreen">{(rca.confidence_score * 100).toFixed(0)}%</p>
                        </div>
                        <div>
                          <span className="text-xs font-heading text-taupe uppercase tracking-wide">Severity</span>
                          <p className={`text-2xl font-heading font-bold ${
                            rca.severity === 'CRITICAL' ? 'text-red-600' :
                            rca.severity === 'HIGH' ? 'text-orange-600' :
                            rca.severity === 'MEDIUM' ? 'text-gold' : 'text-deepgreen'
                          }`}>
                            {rca.severity}
                          </p>
                        </div>
                      </div>

                      {/* Related Incidents */}
                      {rca.related_incidents && rca.related_incidents.length > 0 && (
                        <div className="mt-4 pt-4 border-t border-taupe/20">
                          <p className="text-xs font-heading font-bold text-taupe uppercase tracking-wide mb-2">Related Incidents</p>
                          <div className="flex flex-wrap gap-2">
                            {rca.related_incidents.map((id, idx) => (
                              <span key={idx} className="px-3 py-1 bg-gold/10 text-olive text-sm font-heading rounded border border-gold/20">
                                {id}
                              </span>
                            ))}
                          </div>
                        </div>
                      )}
                    </div>
                  )}
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default AnomalyPanel;
