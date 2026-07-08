// API service for communicating with the FastAPI backend.
// In dev, Vite proxies /api to localhost:8000; in production the backend
// serves the built frontend, so relative URLs work everywhere. Set
// VITE_API_URL to point at a backend on a different origin.
const API_BASE_URL = import.meta.env.VITE_API_URL || '';

const CONNECTION_ERROR =
  'Cannot connect to the backend server. Make sure it is running (see README).';

async function parseError(response, fallback) {
  try {
    const error = await response.json();
    return error.detail || fallback;
  } catch {
    return `Server error: ${response.status} ${response.statusText}`;
  }
}

class ApiService {
  /**
   * Upload and analyze a log file
   * @param {File} file - The log file to upload
   * @returns {Promise<Object>} Analysis results
   */
  async uploadLog(file) {
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch(`${API_BASE_URL}/api/upload`, {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error(await parseError(response, 'Upload failed'));
      }

      return await response.json();
    } catch (error) {
      if (error.message === 'Failed to fetch') {
        throw new Error(CONNECTION_ERROR);
      }
      throw error;
    }
  }

  /**
   * Get parsed logs
   * @returns {Promise<Object>} Parsed logs data
   */
  async getLogs() {
    const response = await fetch(`${API_BASE_URL}/api/logs`);
    if (!response.ok) {
      throw new Error('Failed to fetch logs');
    }
    return await response.json();
  }

  /**
   * Get detected anomalies
   * @returns {Promise<Object>} Anomalies data
   */
  async getAnomalies() {
    const response = await fetch(`${API_BASE_URL}/api/anomalies`);
    if (!response.ok) {
      throw new Error('Failed to fetch anomalies');
    }
    return await response.json();
  }

  /**
   * Get AI-generated summary
   * @returns {Promise<Object>} Summary data
   */
  async getSummary() {
    const response = await fetch(`${API_BASE_URL}/api/summary`);
    if (!response.ok) {
      throw new Error('Failed to fetch summary');
    }
    return await response.json();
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
    } catch {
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
        throw new Error(await parseError(response, 'AI analysis failed'));
      }

      return await response.json();
    } catch (error) {
      if (error.message === 'Failed to fetch') {
        throw new Error(CONNECTION_ERROR);
      }
      throw error;
    }
  }

  /**
   * Get ChromaDB indexing status
   * @returns {Promise<Object>} Indexing status
   */
  async getIndexingStatus() {
    const response = await fetch(`${API_BASE_URL}/api/indexing-status`);
    if (!response.ok) {
      throw new Error('Failed to fetch indexing status');
    }
    return await response.json();
  }

  /**
   * Perform Root Cause Analysis on an anomaly
   * @param {Object} anomalyData - Anomaly data including template, samples, cluster info
   * @returns {Promise<Object>} RCA results
   */
  async performRCA(anomalyData) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/rca`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(anomalyData),
      });

      if (!response.ok) {
        throw new Error(await parseError(response, 'RCA analysis failed'));
      }

      return await response.json();
    } catch (error) {
      if (error.message === 'Failed to fetch') {
        throw new Error(CONNECTION_ERROR);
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
    const response = await fetch(`${API_BASE_URL}/api/rca/history?limit=${limit}`);
    if (!response.ok) {
      throw new Error('Failed to fetch RCA history');
    }
    return await response.json();
  }
}

export default new ApiService();
