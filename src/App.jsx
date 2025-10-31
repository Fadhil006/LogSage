


import React, { useState, useEffect } from 'react'
import Header from './components/Header'
import Hero from './components/Hero'
import Dashboard from './components/Dashboard'
import UploadSection from './components/UploadSection'
import Features from './components/Features'
import Docs from './components/Docs'
import apiService from './services/api'

// Initialize dark mode immediately before component renders
const getInitialDarkMode = () => {
  const savedMode = localStorage.getItem('darkMode')
  if (savedMode !== null) {
    return savedMode === 'true'
  }
  return true // Default to dark mode
}

// Apply dark mode class immediately
if (getInitialDarkMode()) {
  document.documentElement.classList.add('dark')
} else {
  document.documentElement.classList.remove('dark')
}

function App() {
  const [currentView, setCurrentView] = useState('home')
  const [analysisData, setAnalysisData] = useState(null)
  const [apiStatus, setApiStatus] = useState({ connected: false, geminiConfigured: false })
  const [darkMode, setDarkMode] = useState(getInitialDarkMode())

  useEffect(() => {
    checkApiHealth()
    // Save dark mode to localStorage if not already saved
    if (localStorage.getItem('darkMode') === null) {
      localStorage.setItem('darkMode', 'true')
    }
  }, [])

  useEffect(() => {
    // Apply dark mode to document
    if (darkMode) {
      document.documentElement.classList.add('dark')
    } else {
      document.documentElement.classList.remove('dark')
    }
    localStorage.setItem('darkMode', darkMode)
  }, [darkMode])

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
    <div className="min-h-screen bg-background dark:bg-deepgreen transition-colors duration-300">
      <Header onNavigate={handleNavigate} darkMode={darkMode} setDarkMode={setDarkMode} apiStatus={apiStatus} currentView={currentView} />

      <div className={`max-w-screen-2xl mx-auto ${currentView !== 'home' ? 'pt-20' : ''}`}>
        {currentView === 'home' && <Hero onNavigate={handleNavigate} apiStatus={apiStatus} />}
        {currentView === 'upload' && <UploadSection onUpload={handleUpload} />}
        {currentView === 'dashboard' && <Dashboard analysisData={analysisData} />}
        {currentView === 'features' && <Features />}
        {currentView === 'docs' && <Docs />}

        <footer className="border-t border-deepgreen/10 dark:border-gold/20 py-8 mt-20 transition-colors duration-300">
          <div className="px-4 sm:px-6 lg:px-12 text-center">
            <p className="text-taupe dark:text-offwhite/70 text-sm transition-colors duration-300">
              Made with <span className="text-red-500">❤️</span> by the LogSage Team
            </p>
          </div>
        </footer>
      </div>
    </div>
  )
}

export default App
