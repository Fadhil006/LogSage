import React, { useState } from 'react'

const UploadSection = ({ onUpload }) => {
  const [isDragging, setIsDragging] = useState(false)
  const [isUploading, setIsUploading] = useState(false)
  const [uploadStatus, setUploadStatus] = useState('')

  const handleDragOver = (e) => {
    e.preventDefault()
    setIsDragging(true)
  }

  const handleDragLeave = () => {
    setIsDragging(false)
  }

  const handleDrop = (e) => {
    e.preventDefault()
    setIsDragging(false)
    const files = e.dataTransfer.files
    if (files.length > 0) {
      handleFileUpload(files[0])
    }
  }

  const handleFileUpload = async (file) => {
    setIsUploading(true)
    setUploadStatus('Uploading file...')
    try {
      if (onUpload) {
        setUploadStatus('Parsing with Drain3...')
        await onUpload(file)
        // Navigation happens in onUpload callback - no delay needed
      }
    } catch (error) {
      // Upload failed - reset state
      setUploadStatus('')
      setIsUploading(false)
      alert(`Upload failed: ${error.message}`)
    }
    // Don't set isUploading false here - let parent component handle it
  }

  return (
    <div className="flex flex-col items-center justify-center py-16 px-4 sm:px-6 lg:px-12">
      <h2 className="text-5xl sm:text-6xl font-bold text-deepgreen mb-4 font-heading">Upload Your Logs</h2>
      <p className="text-deepgreen/70 text-lg mb-12 max-w-2xl text-center">
        Drop your log files here and let AI analyze them for patterns, anomalies, and insights.
      </p>
      
      <div
        className={`w-full max-w-3xl border-2 border-dashed rounded-[1.25rem] p-16 text-center transition-all duration-300 ${
          isDragging 
            ? 'border-olive bg-olive/5 scale-105 shadow-xl' 
            : 'border-deepgreen/20 bg-white/50 hover:border-gold hover:bg-white/80 hover:shadow-lg'
        }`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        <div className="flex flex-col items-center space-y-6">
          <div className="w-20 h-20 bg-olive/10 rounded-xl flex items-center justify-center">
            <svg className="w-12 h-12 text-olive" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
            </svg>
          </div>
          <div>
            <p className="text-deepgreen font-semibold text-lg mb-2">Drag & drop your log file here</p>
            <p className="text-deepgreen/60 text-sm">Supports .log and .txt files</p>
          </div>
          <div className="flex items-center space-x-4 w-full max-w-xs">
            <div className="flex-1 h-px bg-deepgreen/20"></div>
            <span className="text-deepgreen/40 text-sm">or</span>
            <div className="flex-1 h-px bg-deepgreen/20"></div>
          </div>
          <label className="cursor-pointer">
            <input
              type="file"
              className="hidden"
              onChange={(e) => e.target.files[0] && handleFileUpload(e.target.files[0])}
              accept=".log,.txt"
            />
            <span className="inline-block bg-olive text-offwhite px-10 py-4 rounded-full font-bold hover:bg-gold hover:shadow-xl transform hover:scale-105 transition-all duration-300">
              Browse Files
            </span>
          </label>
        </div>
      </div>

      {isUploading && (
        <div className="mt-12 flex flex-col items-center space-y-6">
          <div className="relative">
            <div className="w-20 h-20 border-4 border-gold/30 border-t-olive rounded-full animate-spin"></div>
            <div className="absolute inset-0 w-20 h-20 border-4 border-olive/20 border-b-gold rounded-full animate-spin" style={{ animationDirection: 'reverse', animationDuration: '1.5s' }}></div>
          </div>
          <div className="text-center">
            <p className="text-deepgreen font-semibold text-lg">{uploadStatus || 'Analyzing your logs with Drain3...'}</p>
            <p className="text-deepgreen/60 text-sm mt-2">Parsing patterns and clustering logs</p>
          </div>
          <div className="flex items-center space-x-2 text-xs text-deepgreen/50">
            <div className="w-2 h-2 bg-olive rounded-full animate-pulse"></div>
            <span>Fast parsing</span>
            <div className="w-2 h-2 bg-gold rounded-full animate-pulse" style={{ animationDelay: '0.3s' }}></div>
            <span>Storing clusters</span>
            <div className="w-2 h-2 bg-olive rounded-full animate-pulse" style={{ animationDelay: '0.6s' }}></div>
            <span>Preparing dashboard</span>
          </div>
        </div>
      )}
    </div>
  )
}

export default UploadSection
