# LogSage Backend API

FastAPI backend for LogSage - intelligent log analysis tool with Drain3 clustering and Gemini AI.

## Quick Start

### 1. Install Dependencies

```bash
cd log-sage-demo-main
pip install -r requirements.txt
```

### 2. Configure Gemini API Key

Edit `src/custom/config.py` and add your Gemini API key:

```python
GEMINI_API_KEY = "your-gemini-api-key-here"
```

Get your API key from: https://makersuite.google.com/app/apikey

### 3. Run the API Server

```bash
python api.py
```

The API will start on `http://localhost:8000`

## API Endpoints

### Health Check
- **GET** `/api/health`
- Returns API status and Gemini configuration

### Upload Log
- **POST** `/api/upload`
- Upload a log file for analysis
- Accepts `.log` and `.txt` files
- Returns: parsed logs, anomalies, AI summary, stats

### Get Logs
- **GET** `/api/logs`
- Returns parsed log entries

### Get Anomalies
- **GET** `/api/anomalies`
- Returns detected anomalies

### Get Summary
- **GET** `/api/summary`
- Returns AI-generated insights

## Response Format

### Upload Response Example
```json
{
  "success": true,
  "filename": "app.log",
  "stats": {
    "total_logs": 1247,
    "total_patterns": 45,
    "anomaly_count": 12,
    "health_score": 87.5
  },
  "anomalies": [
    {
      "id": 1,
      "template": "Database connection timeout after <*> seconds",
      "count": 23,
      "severity": "High",
      "frequency": 1.84
    }
  ],
  "parsed_logs": [
    {
      "id": 1,
      "timestamp": "2025-10-31",
      "level": "ERROR",
      "message": "Database connection timeout"
    }
  ],
  "ai_summary": "Analysis shows increased database connectivity issues..."
}
```

## Technology Stack

- **FastAPI** - Modern Python web framework
- **Drain3** - Log parsing and pattern extraction
- **Google Gemini AI** - Natural language insights
- **Uvicorn** - ASGI server

## CORS Configuration

The API is configured to accept requests from:
- `http://localhost:5173` (Vite dev server)
- `http://localhost:3000` (React dev server)

## Development

### File Structure
```
log-sage-demo-main/
├── api.py                    # FastAPI server
├── requirements.txt          # Python dependencies
├── src/
│   └── custom/
│       ├── config.py         # Configuration
│       ├── enhanced_parser.py # Log parser with Drain3
│       └── llm_analyzer.py   # Gemini AI integration
└── data/                     # Sample logs
```

### Testing the API

1. Check health:
```bash
curl http://localhost:8000/api/health
```

2. Upload a log file:
```bash
curl -X POST -F "file=@data/logs.txt" http://localhost:8000/api/upload
```

## Notes

- The API stores analysis results in memory (resets on restart)
- For production use, implement persistent storage
- Adjust `RARE_PATTERN_THRESHOLD` in `config.py` to tune anomaly detection
- Enable/disable LLM features in `config.py` for performance tuning
