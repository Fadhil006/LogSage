


import React, { useState, useEffect } from 'react'
import Header from './components/Header'
import Hero from './components/Hero'
import Dashboard from './components/Dashboard'
import UploadSection from './components/UploadSection'
import Features from './components/Features'
import Docs from './components/Docs'
import apiService from './services/api'

function App() {
  const [currentView, setCurrentView] = useState('home')
  const [analysisData, setAnalysisData] = useState(null)
  const [apiStatus, setApiStatus] = useState({ connected: false, geminiConfigured: false })

  // Check API health on mount
  useEffect(() => {
    checkApiHealth()
  }, [])

  const checkApiHealth = async () => {
    try {
      const health = await apiService.checkHealth()
      setApiStatus({
        connected: health.status === 'healthy',
        geminiConfigured: health.gemini_configured
      })
    } catch (error) {
      console.error('API health check failed:', error)
      setApiStatus({ connected: false, geminiConfigured: false })
    }
  }

  const handleUpload = async (file) => {
    console.log('File uploaded:', file.name)
    try {
      // Call backend API to analyze the log
      const result = await apiService.uploadLog(file)
      console.log('Analysis result:', result)
      
      // Store analysis data for dashboard
      setAnalysisData(result)
      
      // Navigate to dashboard immediately after successful upload
      setCurrentView('dashboard')
    } catch (error) {
      console.error('Upload failed:', error)
      alert(`Upload failed: ${error.message}`)
      throw error // Re-throw so UploadSection can handle it
    }
  }

  const handleNavigate = (view) => {
    setCurrentView(view)
  }

  return (
    <div className="min-h-screen bg-background">
      <div className="max-w-screen-2xl mx-auto">
        <Header onNavigate={handleNavigate} />
        
        {currentView === 'home' && <Hero onNavigate={handleNavigate} apiStatus={apiStatus} />}
        {currentView === 'upload' && <UploadSection onUpload={handleUpload} />}
        {currentView === 'dashboard' && <Dashboard analysisData={analysisData} />}
        {currentView === 'features' && <Features />}
        {currentView === 'docs' && <Docs />}
        
        {/* Footer */}
        <footer className="border-t border-deepgreen/10 py-8 mt-20">
          <div className="px-4 sm:px-6 lg:px-12 text-center">
            <p className="text-taupe text-sm">
              Made with <span className="text-red-500">❤️</span> by the LogSage Team
            </p>
          </div>
        </footer>
      </div>
    </div>
  )
}

export default App
