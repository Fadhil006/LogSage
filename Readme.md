# LogSage 🌲
AI-powered log analysis — clean, minimal, and focused.

[![React](https://img.shields.io/badge/React-19.1.1-154001?logo=react&logoColor=white)](https://reactjs.org/) 
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-877C46?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/) 
[![Python](https://img.shields.io/badge/Python-3.8+-154001?logo=python&logoColor=white)](https://www.python.org/) 
[![Tailwind](https://img.shields.io/badge/Tailwind-v4.1.16-877C46?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)

---

A minimal, modern platform that combines Drain3 log clustering with Google Gemini to provide fast, human-friendly insights from your logs. Upload a log file, get structured patterns, anomalies, and an AI summary.

Why LogSage?
- Fast log clustering with Drain3
- Natural-language summaries using Google Gemini
- Simple upload-based workflow (no hardcoded paths)
- Clean React + Tailwind UI for quick exploration

---

Quick Start

Prerequisites
- Node.js 18+
- Python 3.8+
- Gemini API key (create at https://makersuite.google.com/app/apikey)

1) Backend
```bash
cd backend
# add your Gemini key to backend/src/custom/config.py:
# GEMINI_API_KEY = "your-gemini-api-key"
pip install -r requirements.txt
python api.py
```
Backend: http://localhost:8000 — API docs: http://localhost:8000/docs

2) Frontend
```bash
# from project root
cd LogSage
npm install
npm run dev
```
Frontend: http://localhost:5174

---

Core Features
- Log parsing & clustering (Drain3)
- Rare-pattern / anomaly detection
- AI-generated summaries & recommendations (Gemini)
- Interactive dashboard: logs, patterns, anomalies, summary
- Drag & drop file upload for `.log` / `.txt`

API (selected)
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | /api/health | Check API and Gemini config |
| POST | /api/upload | Upload & analyze log file |
| GET | /api/logs | Retrieve parsed log entries |
| GET | /api/anomalies | Get detected anomalies |
| GET | /api/summary | Get AI-generated summary |

Example upload (curl)
```bash
curl -X POST http://localhost:8000/api/upload -F "file=@/path/to/logfile.txt"
```

Configuration
- backend/src/custom/config.py
  - GEMINI_API_KEY: required for AI summaries
  - RARE_PATTERN_THRESHOLD, FREQUENCY_THRESHOLD, MAX_CHILD_NODES — Drain3 tuning

Frontend
- src/services/api.js — API base URL (default: http://localhost:8000)

Project structure (high level)
- backend/ — FastAPI backend, Drain3 parsers, Gemini integration
- LogSage/ — React + Vite + Tailwind frontend
- README.md — this file

Troubleshooting (quick)
- Port 8000 in use: identify and kill process
- 500 on upload: check file size (<10MB recommended) and backend logs
- Missing `other` directory (Drain3 state): create backend/other or log-sage-demo-main/other
- No AI responses: ensure GEMINI_API_KEY is valid and available

Development tips
- Backend dev: run `python api.py` with auto-reload (where supported)
- Frontend dev: `npm run dev`
- Lint & format: follow ESLint (frontend) and PEP8 (backend)

Contributing
1. Fork → new branch (`feature/…`)
2. Implement and test
3. Open a PR with a clear description

License
MIT — see LICENSE for details.

Support
- Issues: https://github.com/Asterisk-Hunter/LogSage/issues
- Discussions: https://github.com/Asterisk-Hunter/LogSage/discussions
- Email: support@logsage.dev

---

Made with care — the LogSage Team 🌿
```