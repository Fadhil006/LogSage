# LogSage - Full Stack Setup Guide

## 🚀 Quick Start

### Prerequisites
- **Node.js** 18+ (for frontend)
- **Python** 3.8+ (for backend)
- **Gemini API Key** (get from https://makersuite.google.com/app/apikey)

---

## Backend Setup

### 1. Navigate to backend directory
```powershell
cd log-sage-demo-main
```

### 2. Install Python dependencies
```powershell
pip install -r requirements.txt
```

### 3. Configure Gemini API Key
Edit `src/custom/config.py`:
```python
GEMINI_API_KEY = "your-gemini-api-key-here"
```

### 4. Start the API server
```powershell
python api.py
```

Backend will run on: **http://localhost:8000**

---

## Frontend Setup

### 1. Navigate to frontend directory (in new terminal)
```powershell
cd LogSage
```

### 2. Install dependencies
```powershell
npm install
```

### 3. Start development server
```powershell
npm run dev
```

Frontend will run on: **http://localhost:5173**

---

## 🎯 Usage

1. **Open browser**: Navigate to http://localhost:5173
2. **Check API status**: Green indicator in header means backend is connected
3. **Upload logs**: Click "Upload Log" button and select a `.log` or `.txt` file
4. **View analysis**: Dashboard shows:
   - Parsed log entries
   - Detected anomalies with severity
   - AI-generated insights from Gemini
   - Health score and statistics

---

## 📁 Project Structure

```
Logsage-Acsia/
├── LogSage/                  # Frontend (React + Vite)
│   ├── src/
│   │   ├── components/       # UI components
│   │   ├── services/         # API service
│   │   └── App.jsx          # Main app
│   └── package.json
│
└── log-sage-demo-main/       # Backend (FastAPI + Drain3 + Gemini)
    ├── api.py               # FastAPI server
    ├── src/custom/
    │   ├── config.py        # Configuration
    │   ├── enhanced_parser.py # Log parsing
    │   └── llm_analyzer.py  # AI analysis
    └── requirements.txt
```

---

## 🔧 Configuration

### Backend (`log-sage-demo-main/src/custom/config.py`)
- `GEMINI_API_KEY` - Your Gemini API key
- `RARE_PATTERN_THRESHOLD` - Anomaly detection sensitivity (default: 2)
- `FREQUENCY_THRESHOLD` - Pattern frequency threshold (default: 0.05)

### Frontend (`LogSage/src/services/api.js`)
- `API_BASE_URL` - Backend URL (default: http://localhost:8000)

---

## 🐛 Troubleshooting

### Backend not connecting
- Check if Python server is running on port 8000
- Verify Gemini API key is configured in `config.py`
- Check terminal for error messages

### CORS errors
- Make sure backend is running before frontend
- Verify CORS settings in `api.py` include your frontend URL

### Upload fails
- Ensure file is `.log` or `.txt` format
- Check file size (large files may take longer)
- Look at backend terminal for detailed errors

---

## 📝 Sample Log Files

Sample logs are in `log-sage-demo-main/data/` directory for testing.

---

## 🌟 Features

- ✅ **AI-Powered Analysis** - Gemini AI provides natural language insights
- ✅ **Smart Anomaly Detection** - Drain3 algorithm finds unusual patterns
- ✅ **Real-time Dashboard** - Live statistics and health monitoring
- ✅ **Pattern Recognition** - Automatic log clustering and categorization
- ✅ **Modern UI** - Clean, Apple-inspired design

---

## 📚 API Documentation

Full API documentation available at: http://localhost:8000/docs (when server is running)

---

Made with ❤️ by the LogSage Team
