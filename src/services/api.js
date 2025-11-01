// API service for communicating with FastAPI backend

const API_BASE_URL = 'http://localhost:8000';

class ApiService {
  /**
   * Upload and analyze a log file
   * @param {File} file - The log file to upload
   * @returns {Promise<Object>} Analysis results
   */
  async uploadLog(file) {
    console.log('[API] uploadLog called with file:', file.name, 'size:', file.size);
    const formData = new FormData();
    formData.append('file', file);

    try {
      console.log('[API] Sending POST request to', `${API_BASE_URL}/api/upload`);
      const response = await fetch(`${API_BASE_URL}/api/upload`, {
        method: 'POST',
        body: formData,
      });

      console.log('[API] Response status:', response.status, response.statusText);

      if (!response.ok) {
        let errorMsg = 'Upload failed';
        try {
          const error = await response.json();
          errorMsg = error.detail || errorMsg;
        } catch {
          errorMsg = `Server error: ${response.status} ${response.statusText}`;
        }
        throw new Error(errorMsg);
      }

      const data = await response.json();
      console.log('[API] Upload successful, received data:', data);
      return data;
    } catch (error) {
      console.error('[API] Error uploading log:', error);
      // Provide more helpful error message
      if (error.message === 'Failed to fetch') {
        throw new Error('Cannot connect to backend server. Make sure it is running on http://localhost:8000');
      }
      throw error;
    }
  }

  /**
   * Get parsed logs
   * @returns {Promise<Object>} Parsed logs data
   */
  async getLogs() {
    try {
      const response = await fetch(`${API_BASE_URL}/api/logs`);

      if (!response.ok) {
        throw new Error('Failed to fetch logs');
      }

      return await response.json();
    } catch (error) {
      console.error('Error fetching logs:', error);
      throw error;
    }
  }

  /**
   * Get detected anomalies
   * @returns {Promise<Object>} Anomalies data
   */
  async getAnomalies() {
    try {
      const response = await fetch(`${API_BASE_URL}/api/anomalies`);

      if (!response.ok) {
        throw new Error('Failed to fetch anomalies');
      }

      return await response.json();
    } catch (error) {
      console.error('Error fetching anomalies:', error);
      throw error;
    }
  }

  /**
   * Get AI-generated summary
   * @returns {Promise<Object>} Summary data
   */
  async getSummary() {
    try {
      const response = await fetch(`${API_BASE_URL}/api/summary`);

      if (!response.ok) {
        throw new Error('Failed to fetch summary');
      }

      return await response.json();
    } catch (error) {
      console.error('Error fetching summary:', error);
      throw error;
    }
  }

  /**
   * Check API health
   * @returns {Promise<Object>} Health status
   */
  async checkHealth() {
    try {
      const response = await fetch(`${API_BASE_URL}/api/health`);

      if (!response.ok) {
        throw new Error('API health check failed');
      }

      return await response.json();
    } catch (error) {
      console.error('Error checking API health:', error);
      return { status: 'unavailable', gemini_configured: false };
    }
  }

  /**
   * Analyze clusters with AI (on-demand Gemini analysis)
   * @returns {Promise<Object>} AI insights for all clusters
   */
  async analyzeClusters() {
    try {
      const response = await fetch(`${API_BASE_URL}/api/analyze-clusters`, {
        method: 'POST',
      });

      if (!response.ok) {
        let errorMsg = 'AI analysis failed';
        try {
          const error = await response.json();
          errorMsg = error.detail || errorMsg;
        } catch {
          errorMsg = `Server error: ${response.status} ${response.statusText}`;
        }
        throw new Error(errorMsg);
      }

      return await response.json();
    } catch (error) {
      console.error('Error analyzing clusters:', error);
      if (error.message === 'Failed to fetch') {
        throw new Error('Cannot connect to backend server. Make sure it is running on http://localhost:8000');
      }
      throw error;
    }
  }

  /**
   * Get ChromaDB indexing status
   * @returns {Promise<Object>} Indexing status
   */
  async getIndexingStatus() {
    try {
      const response = await fetch(`${API_BASE_URL}/api/indexing-status`);

      if (!response.ok) {
        throw new Error('Failed to fetch indexing status');
      }

      return await response.json();
    } catch (error) {
      console.error('Error fetching indexing status:', error);
      throw error;
    }
  }

  /**
   * Perform Root Cause Analysis on an anomaly
   * @param {Object} anomalyData - Anomaly data including template, samples, cluster info
   * @returns {Promise<Object>} RCA results
   */
  async performRCA(anomalyData) {
    console.log('[API] performRCA called with data:', anomalyData);
    try {
      const response = await fetch(`${API_BASE_URL}/api/rca`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(anomalyData),
      });

      console.log('[API] RCA Response status:', response.status, response.statusText);

      if (!response.ok) {
        let errorMsg = 'RCA analysis failed';
        try {
          const error = await response.json();
          errorMsg = error.detail || errorMsg;
        } catch {
          errorMsg = `Server error: ${response.status} ${response.statusText}`;
        }
        throw new Error(errorMsg);
      }

      const data = await response.json();
      console.log('[API] RCA successful, received data:', data);
      return data;
    } catch (error) {
      console.error('[API] Error performing RCA:', error);
      if (error.message === 'Failed to fetch') {
        throw new Error('Cannot connect to backend server. Make sure it is running on http://localhost:8000');
      }
      throw error;
    }
  }

  /**
   * Get RCA history
   * @param {number} limit - Maximum number of results to return
   * @returns {Promise<Object>} RCA history
   */
  async getRCAHistory(limit = 10) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/rca/history?limit=${limit}`);

      if (!response.ok) {
        throw new Error('Failed to fetch RCA history');
      }

      return await response.json();
    } catch (error) {
      console.error('Error fetching RCA history:', error);
      throw error;
    }
  }
}

export default new ApiService();
