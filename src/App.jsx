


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
    } catch {
      // API health check failed - using default status
      setApiStatus({ connected: false, geminiConfigured: false })
    }
  }

  const handleUpload = async (file) => {
    console.log('handleUpload called with file:', file.name)
    try {
      console.log('Uploading to API...')
      const result = await apiService.uploadLog(file)
      console.log('Upload successful, result:', result)
      setAnalysisData(result)
      setCurrentView('dashboard')
      // Auto scroll to top when navigating to dashboard
      setTimeout(() => {
        window.scrollTo({ top: 0, behavior: 'smooth' })
      }, 100)
    } catch (error) {
      console.error('Upload error:', error)
      alert(`Upload failed: ${error.message}`)
      throw error
    }
  }

  const handleNavigate = (view) => {
    setCurrentView(view)
  }

  return (
    <div className="min-h-screen bg-background">
      <Header onNavigate={handleNavigate} apiStatus={apiStatus} currentView={currentView} />

      <div className={`max-w-screen-2xl mx-auto ${currentView !== 'home' ? 'pt-20' : ''}`}>
        {currentView === 'home' && <Hero onNavigate={handleNavigate} apiStatus={apiStatus} />}
        {currentView === 'upload' && <UploadSection onUpload={handleUpload} />}
        {currentView === 'dashboard' && <Dashboard analysisData={analysisData} onNavigate={handleNavigate} />}
        {currentView === 'features' && <Features />}
        {currentView === 'docs' && <Docs />}

        <footer className="border-t border-deepgreen/10 py-8 mt-20">
          <div className="px-4 sm:px-6 lg:px-12">
            <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
              <p className="text-taupe text-sm">
                Made with <span className="text-red-500">❤️</span> by the LogSage Team
              </p>
              {apiStatus && (
                <div className={`flex items-center space-x-2 px-4 py-2 rounded-full border text-xs font-medium ${apiStatus.connected
                  ? 'bg-green-50 text-black border-green-500 shadow-[0_0_15px_rgba(34,197,94,0.6)]'
                  : 'bg-yellow-50 border-yellow-200 text-yellow-700'
                  }`}>
                  <div className={`w-2 h-2 rounded-full ${apiStatus.connected ? 'bg-green-500' : 'bg-yellow-500'} animate-pulse`}></div>
                  <span>
                    {apiStatus.connected ? 'Backend Connected' : 'Backend Offline'}
                  </span>
                </div>
              )}
            </div>
          </div>
        </footer>
      </div>
    </div>
  )
}

export default App
