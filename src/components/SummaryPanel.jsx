import React from 'react';

const SummaryPanel = ({ summary }) => {
  const defaultSummary = '📊 Analysis Complete: Detected increased error rates related to database connectivity in the last 24 hours. Connection timeouts spiked by 340% at 14:32 UTC. Recommend immediate investigation of database connection pool settings.'
  
  return (
    <div className="bg-white/60 backdrop-blur rounded-[1.25rem] p-8 border border-deepgreen/10 hover:shadow-lg transition-all duration-300">
      <div className="flex items-center mb-4">
        <div className="w-10 h-10 bg-olive/10 rounded-xl flex items-center justify-center mr-4">
          <svg className="w-6 h-6 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
          </svg>
        </div>
        <h2 className="text-2xl font-bold text-deepgreen font-heading">AI Insights</h2>
      </div>
      <div className="bg-linear-to-r from-olive/5 to-gold/5 rounded-[1.25rem] p-6 border-l-4 border-olive">
        <p className="text-deepgreen leading-relaxed whitespace-pre-wrap">
          {summary || defaultSummary}
        </p>
        <div className="mt-4 flex items-center space-x-4 text-sm text-deepgreen/60">
          <span className="flex items-center">
            <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            Last updated 2 minutes ago
          </span>
          <span className="flex items-center">
            <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
            </svg>
            High confidence
          </span>
        </div>
      </div>
    </div>
  );
};

export default SummaryPanel;
