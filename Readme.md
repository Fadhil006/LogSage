# LogSage# LogSage# LogSage# 🌲 LogSage# 🌲 LogSage



**AI-Powered Intelligent Log Analysis Platform**



[![React](https://img.shields.io/badge/React-19.1.1-154001?logo=react&logoColor=white)](https://reactjs.org/)**AI-Powered Intelligent Log Analysis Platform**

[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-877C46?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

[![Python](https://img.shields.io/badge/Python-3.8+-154001?logo=python&logoColor=white)](https://www.python.org/)

[![Tailwind CSS](https://img.shields.io/badge/Tailwind-v4.1.16-877C46?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)

[![React](https://img.shields.io/badge/React-19.1.1-154001?logo=react&logoColor=white)](https://reactjs.org/)**AI-Powered Intelligent Log Analysis Platform**

LogSage combines the power of **Drain3 log clustering** with **Google Gemini AI** to provide intelligent, natural language insights from your system logs. Upload any log file and get instant pattern recognition, anomaly detection, and AI-powered recommendations.

[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-877C46?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

---

[![Python](https://img.shields.io/badge/Python-3.8+-154001?logo=python&logoColor=white)](https://www.python.org/)

## Key Features

[![Tailwind CSS](https://img.shields.io/badge/Tailwind-v4.1.16-877C46?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)

- **AI-Powered Analysis** — Google Gemini generates natural language insights and recommendations

- **Smart Anomaly Detection** — Drain3 algorithm identifies unusual patterns automatically[![React](https://img.shields.io/badge/React-19.1.1-154001?logo=react&logoColor=white)](https://reactjs.org/)**AI-Powered Intelligent Log Analysis Platform****AI-Powered Intelligent Log Analysis Tool**

- **Real-time Dashboard** — Live statistics, health scores, and visual metrics

- **Intelligent Pattern Recognition** — Automatic log clustering and categorizationLogSage combines the power of **Drain3 log clustering** with **Google Gemini AI** to provide intelligent, natural language insights from your system logs. Upload any log file and get instant pattern recognition, anomaly detection, and AI-powered recommendations.

- **Modern UI** — Clean, Apple-inspired design with React + Tailwind CSS v4

- **Lightning Fast** — Efficient parsing with FastAPI backend and Drain3 clustering[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-877C46?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

- **Drag & Drop Upload** — Simple file upload interface for `.log` and `.txt` files

- **Flexible Architecture** — Upload-based workflow, no hardcoded file paths---



---[![Python](https://img.shields.io/badge/Python-3.8+-154001?logo=python&logoColor=white)](https://www.python.org/)



## Quick Start## Key Features



### Prerequisites[![Tailwind CSS](https://img.shields.io/badge/Tailwind-v4.1.16-877C46?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)



- **Node.js** 18.0 or higher- **AI-Powered Analysis** — Google Gemini generates natural language insights and recommendations

- **Python** 3.8 or higher  

- **Gemini API Key** ([Get one free here](https://makersuite.google.com/app/apikey))- **Smart Anomaly Detection** — Drain3 algorithm identifies unusual patterns automatically[![React](https://img.shields.io/badge/React-19.1.1-61DAFB?logo=react)](https://reactjs.org/)LogSage combines Drain3 log clustering with Google Gemini AI to provide natural language insights from your system logs.



### Installation- **Real-time Dashboard** — Live statistics, health scores, and visual metrics



#### 1. Configure Gemini API Key- **Intelligent Pattern Recognition** — Automatic log clustering and categorizationLogSage combines the power of **Drain3 log clustering** with **Google Gemini AI** to provide intelligent, natural language insights from your system logs. Upload any log file and get instant pattern recognition, anomaly detection, and AI-powered recommendations.



```bash- **Modern UI** — Clean, Apple-inspired design with React + Tailwind CSS v4

# Edit the config file

cd backend/src/custom- **Lightning Fast** — Efficient parsing with FastAPI backend and Drain3 clustering[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-009688?logo=fastapi)](https://fastapi.tiangolo.com/)

# Open config.py and add your key:

GEMINI_API_KEY = "your-actual-gemini-api-key-here"- **Drag & Drop Upload** — Simple file upload interface for `.log` and `.txt` files

```

- **Flexible Architecture** — Upload-based workflow, no hardcoded file paths---

#### 2. Start Backend Server



```bash

cd backend---[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python)](https://www.python.org/)---



# Install Python dependencies

pip install -r requirements.txt

## Quick Start## Key Features

# Start FastAPI server

python api.py

```

### Prerequisites[![Tailwind CSS](https://img.shields.io/badge/Tailwind-v4.1.16-38B2AC?logo=tailwind-css)](https://tailwindcss.com/)

**Backend running at:** http://localhost:8000  

**API Docs available at:** http://localhost:8000/docs



#### 3. Start Frontend- **Node.js** 18.0 or higher- **AI-Powered Analysis** — Google Gemini generates natural language insights and recommendations



```bash- **Python** 3.8 or higher  

# From the root directory

- **Gemini API Key** ([Get one free here](https://makersuite.google.com/app/apikey))- **Smart Anomaly Detection** — Drain3 algorithm identifies unusual patterns automatically## ✨ Features

# Install Node dependencies

npm install



# Start development server### Installation- **Real-time Dashboard** — Live statistics, health scores, and visual metrics

npm run dev

```



**Frontend running at:** http://localhost:5174#### 1. Configure Gemini API Key- **Intelligent Pattern Recognition** — Automatic log clustering and categorizationLogSage combines the power of **Drain3 log clustering** with **Google Gemini AI** to provide intelligent, natural language insights from your system logs. Upload any log file and get instant pattern recognition, anomaly detection, and AI-powered recommendations.



#### 4. Open in Browser



Navigate to **http://localhost:5174** and start uploading log files!```bash- **Modern UI** — Clean, Apple-inspired design with React + Tailwind CSS v4



---# Edit the config file



## Project Structurecd backend/src/custom- **Lightning Fast** — Efficient parsing with FastAPI backend and Drain3 clustering- 🤖 **AI-Powered Analysis** - Gemini AI provides natural language insights



```# Open config.py and add your key:

logsage/

│GEMINI_API_KEY = "your-actual-gemini-api-key-here"- **Drag & Drop Upload** — Simple file upload interface for `.log` and `.txt` files

├── backend/                          # Backend Application (FastAPI)

│   ├── api.py                       # FastAPI server & endpoints```

│   ├── src/

│   │   ├── custom/- **Flexible Architecture** — Upload-based workflow, no hardcoded file paths---- 🔍 **Smart Anomaly Detection** - Drain3 algorithm identifies unusual patterns

│   │   │   ├── config.py            # Configuration (API keys)

│   │   │   ├── enhanced_parser.py   # Main log parser (Drain3)#### 2. Start Backend Server

│   │   │   ├── llm_analyzer.py      # Gemini AI integration

│   │   │   └── dlt_parser.py        # DLT format parser

│   │   └── external/                # External dependencies

│   ├── data/                        # Sample log files (optional)```bash

│   ├── other/                       # Drain3 state persistence

│   └── requirements.txt             # Python dependenciescd backend---- 📊 **Real-time Dashboard** - Live statistics and health monitoring

│

├── src/                             # Frontend Source

│   ├── components/                  # React UI Components

│   │   ├── Header.jsx              # Navigation header# Install Python dependencies

│   │   ├── UploadSection.jsx       # File upload interface

│   │   ├── Dashboard.jsx           # Main dashboard viewpip install -r requirements.txt

│   │   ├── LogView.jsx             # Parsed log viewer

│   │   ├── AnomalyPanel.jsx        # Anomaly detection panel## Quick Start## ✨ Key Features- 🎯 **Pattern Recognition** - Automatic log clustering and categorization

│   │   └── SummaryPanel.jsx        # AI insights panel

│   ├── services/# Start FastAPI server

│   │   └── api.js                  # Backend API service

│   ├── App.jsx                     # Main applicationpython api.py

│   └── index.css                   # Global styles

│```

├── public/                          # Static Assets

│   ├── assets/                     # Images & logos### Prerequisites- 🎨 **Modern UI** - Clean, Apple-inspired design with React + Tailwind CSS

│   └── fonts/                      # Typography files

│**Backend running at:** http://localhost:8000  

├── package.json                    # Frontend dependencies

├── vite.config.js                  # Vite configuration**API Docs available at:** http://localhost:8000/docs

├── tailwind.config.js              # Tailwind CSS config

└── README.md                       # This file

```

#### 3. Start Frontend- **Node.js** 18.0 or higher- 🤖 **AI-Powered Analysis** - Google Gemini generates natural language insights and recommendations- ⚡ **Lightning Fast** - Efficient parsing with FastAPI backend

---



## How to Use

```bash- **Python** 3.8 or higher  

### 1. Upload Logs

- Drag and drop a `.log` or `.txt` file onto the upload area# From the root directory

- Or click "Browse Files" to select from your computer

- **Gemini API Key** ([Get one free here](https://makersuite.google.com/app/apikey))- 🔍 **Smart Anomaly Detection** - Drain3 algorithm identifies unusual patterns automatically

### 2. Automatic Analysis

- Drain3 parses and clusters log patterns# Install Node dependencies

- Gemini AI analyzes patterns and generates insights

- Results displayed in secondsnpm install



### 3. Explore Dashboard

- **Stats Overview**: Total logs, patterns detected, anomalies found

- **Log View**: Browse all parsed log entries with timestamps and levels# Start development server### Installation- 📊 **Real-time Dashboard** - Live statistics, health scores, and visual metrics---

- **Anomaly Panel**: View detected rare patterns and potential issues

- **AI Summary**: Get natural language insights and recommendationsnpm run dev



### 4. Filter & Investigate```

- Filter logs by level (ERROR, WARN, INFO, DEBUG)

- Review anomaly patterns

- Export data for further analysis

**Frontend running at:** http://localhost:5174#### 1. Configure Gemini API Key- 🎯 **Intelligent Pattern Recognition** - Automatic log clustering and categorization

---



## Configuration

#### 4. Open in Browser

### Backend Configuration



**File**: `backend/src/custom/config.py`

Navigate to **http://localhost:5174** and start uploading log files!```bash- 🎨 **Modern UI** - Clean, Apple-inspired design with React + Tailwind CSS v4## 🚀 Quick Start

```python

# API Keys

GEMINI_API_KEY = "your-gemini-api-key"       # Required for AI insights

---# Edit the config file

# Analysis Parameters

RARE_PATTERN_THRESHOLD = 2                    # Min count for normal patterns

FREQUENCY_THRESHOLD = 0.05                    # 5% frequency threshold

MAX_CHILD_NODES = 100                         # Drain3 tree depth## Project Structurecd log-sage-demo-main/src/custom- ⚡ **Lightning Fast** - Efficient parsing with FastAPI backend and Drain3 clustering

```



### Frontend Configuration

```# Open config.py and add your key:

**File**: `src/services/api.js`

logsage/

```javascript

const API_BASE_URL = 'http://localhost:8000';  // Backend URL│GEMINI_API_KEY = "your-actual-gemini-api-key-here"- 📁 **Drag & Drop Upload** - Simple file upload interface for `.log` and `.txt` files### Prerequisites

```

├── backend/                          # Backend Application (FastAPI)

### CORS Configuration

│   ├── api.py                       # FastAPI server & endpoints```

**File**: `backend/api.py`

│   ├── src/

```python

origins = [│   │   ├── custom/- 🔧 **Flexible Architecture** - Upload-based workflow, no hardcoded file paths- Node.js 18+

    "http://localhost:5173",

    "http://localhost:5174",│   │   │   ├── config.py            # Configuration (API keys)

    "http://localhost:3000",

]│   │   │   ├── enhanced_parser.py   # Main log parser (Drain3)#### 2. Start Backend Server

```

│   │   │   ├── llm_analyzer.py      # Gemini AI integration

---

│   │   │   └── dlt_parser.py        # DLT format parser- Python 3.8+

## API Endpoints

│   │   └── external/                # External dependencies

| Method | Endpoint          | Description                          |

|--------|-------------------|--------------------------------------|│   ├── data/                        # Sample log files (optional)```bash

| GET    | `/api/health`     | Check API status & Gemini config    |

| POST   | `/api/upload`     | Upload & analyze log files          |│   ├── other/                       # Drain3 state persistence

| GET    | `/api/logs`       | Retrieve parsed log entries         |

| GET    | `/api/anomalies`  | Get detected anomalies              |│   └── requirements.txt             # Python dependenciescd log-sage-demo-main---- Gemini API Key ([Get one here](https://makersuite.google.com/app/apikey))

| GET    | `/api/summary`    | Get AI-generated summary            |

│

### Example: Upload Logs

├── src/                             # Frontend Source

```bash

curl -X POST http://localhost:8000/api/upload \│   ├── components/                  # React UI Components

  -F "file=@/path/to/your/logfile.txt"

```│   │   ├── Header.jsx              # Navigation header# Install Python dependencies



### Example Response│   │   ├── UploadSection.jsx       # File upload interface



```json│   │   ├── Dashboard.jsx           # Main dashboard viewpip install -r requirements.txt

{

  "stats": {│   │   ├── LogView.jsx             # Parsed log viewer

    "total_logs": 245,

    "pattern_count": 18,│   │   ├── AnomalyPanel.jsx        # Anomaly detection panel## 🚀 Quick Start### 1. Configure API Key

    "anomaly_count": 3,

    "health_score": 94│   │   └── SummaryPanel.jsx        # AI insights panel

  },

  "anomalies": [│   ├── services/# Start FastAPI server

    {

      "pattern": "ERROR Failed to connect to database",│   │   └── api.js                  # Backend API service

      "count": 2,

      "severity": "high"│   ├── App.jsx                     # Main applicationpython api.py```python

    }

  ],│   └── index.css                   # Global styles

  "summary": "Your system is mostly healthy with 3 anomalies detected...",

  "logs": [...]│```

}

```├── public/                          # Static Assets



Full interactive API documentation available at **http://localhost:8000/docs** when the backend is running.│   ├── assets/                     # Images & logos### Prerequisites# Edit: log-sage-demo-main/src/custom/config.py



---│   └── fonts/                      # Typography files



## Tech Stack│**Backend running at:** http://localhost:8000  



### Frontend├── package.json                    # Frontend dependencies

- **React** 19.1.1 — UI library

- **Vite** 7.1.7 — Build tool & dev server├── vite.config.js                  # Vite configuration**API Docs available at:** http://localhost:8000/docsGEMINI_API_KEY = "your-gemini-api-key-here"

- **Tailwind CSS** v4.1.16 — Utility-first CSS

- **Lucide React** — Icon library├── tailwind.config.js              # Tailwind CSS config



### Backend└── README.md                       # This file

- **FastAPI** — Modern Python web framework

- **Uvicorn** — ASGI server with auto-reload```

- **Drain3** — Log clustering & pattern extraction

- **Google Generative AI** — Gemini API integration#### 3. Start Frontend- **Node.js** 18.0 or higher```

- **Python-multipart** — File upload handling

---

### Analysis

- **Drain3 Algorithm** — Efficient log parsing and clustering

- **Gemini 1.5 Flash** — Natural language insights

- **Pattern Recognition** — Frequency-based anomaly detection## How to Use



---```bash- **Python** 3.8 or higher  



## Troubleshooting### 1. Upload Logs



### Backend Won't Start- Drag and drop a `.log` or `.txt` file onto the upload areacd LogSage



**Problem**: `ModuleNotFoundError` or dependency issues- Or click "Browse Files" to select from your computer



**Solution**:- **Gemini API Key** ([Get one free here](https://makersuite.google.com/app/apikey))### 2. Start Backend

```bash

cd backend### 2. Automatic Analysis

pip install -r requirements.txt --upgrade

python api.py- Drain3 parses and clusters log patterns# Install Node dependencies

```

- Gemini AI analyzes patterns and generates insights

**Problem**: Port 8000 already in use

- Results displayed in secondsnpm install```bash

**Solution**:

```bash

# Find and kill the process using port 8000

netstat -ano | findstr :8000### 3. Explore Dashboard

taskkill /PID <process_id> /F

```- **Stats Overview**: Total logs, patterns detected, anomalies found



### Frontend Connection Issues- **Log View**: Browse all parsed log entries with timestamps and levels# Start development server### Installationcd log-sage-demo-main



**Problem**: "Failed to fetch" or CORS errors- **Anomaly Panel**: View detected rare patterns and potential issues



**Solution**:- **AI Summary**: Get natural language insights and recommendationsnpm run dev

1. Ensure backend is running on port 8000

2. Check CORS settings in `backend/api.py`

3. Verify `API_BASE_URL` in `src/services/api.js`

4. Clear browser cache and reload### 4. Filter & Investigate```pip install -r requirements.txt



### No AI Insights Generated- Filter logs by level (ERROR, WARN, INFO, DEBUG)



**Problem**: Empty AI summary or errors in backend logs- Review anomaly patterns



**Solution**:- Export data for further analysis

1. Add valid Gemini API key to `backend/src/custom/config.py`

2. Test key at [Google AI Studio](https://makersuite.google.com/app/apikey)**Frontend running at:** http://localhost:5174#### 1. **Configure Gemini API Key**python api.py

3. Check backend terminal for detailed error messages

4. Ensure `use_llm=True` in parser initialization (default)---



### Upload Fails



**Problem**: 500 Internal Server Error on upload## Configuration



**Solution**:#### 4. Open in Browser```

1. Check file format (must be `.log` or `.txt`)

2. Ensure file size is reasonable (<10MB recommended)### Backend Configuration

3. Create `other/` directory in `backend/`

4. Check backend terminal for detailed stack trace



---**File**: `backend/src/custom/config.py`



## DevelopmentNavigate to **http://localhost:5174** and start uploading log files!```bash🌐 Backend runs on: **http://localhost:8000**



### Run in Development Mode```python



**Terminal 1** (Backend with auto-reload):# API Keys

```bash

cd backendGEMINI_API_KEY = "your-gemini-api-key"       # Required for AI insights

python api.py

```---# Edit the config file



**Terminal 2** (Frontend with HMR - from root):# Analysis Parameters

```bash

npm run devRARE_PATTERN_THRESHOLD = 2                    # Min count for normal patterns

```

FREQUENCY_THRESHOLD = 0.05                    # 5% frequency threshold

### Code Structure

MAX_CHILD_NODES = 100                         # Drain3 tree depth## Project Structurecd log-sage-demo-main/src/custom### 3. Start Frontend

- **Frontend State**: React `useState` for `analysisData` and `apiStatus`

- **API Communication**: Centralized in `src/services/api.js````

- **Backend Processing**: Upload → Save temp file → Drain3 parse → Gemini analysis → JSON response

- **Error Handling**: Try-catch blocks with user-friendly messages



---### Frontend Configuration



## Contributing```# Open config.py and add your key:```bash



We welcome contributions! Here's how to get started:**File**: `src/services/api.js`



1. **Fork the repository**Logsage-Acsia/

2. **Create a feature branch**: `git checkout -b feature/amazing-feature`

3. **Make your changes** and test thoroughly```javascript

4. **Commit your changes**: `git commit -m 'Add amazing feature'`

5. **Push to branch**: `git push origin feature/amazing-feature`const API_BASE_URL = 'http://localhost:8000';  // Backend URL│GEMINI_API_KEY = "your-actual-gemini-api-key-here"cd LogSage

6. **Open a Pull Request**

```

---

├── LogSage/                          # Frontend Application

## License

### CORS Configuration

This project is licensed under the **MIT License**.

│   ├── src/```npm install

---

**File**: `backend/api.py`

## Acknowledgments

│   │   ├── components/               # React UI Components

- **[Drain3](https://github.com/logpai/Drain3)** — Efficient log parsing algorithm by IBM Research

- **[Google Gemini](https://ai.google.dev/)** — AI-powered natural language insights```python

- **[FastAPI](https://fastapi.tiangolo.com/)** — Modern, fast Python web framework

- **[React](https://react.dev/)** — Declarative UI libraryorigins = [│   │   │   ├── Header.jsx           # Navigation headernpm run dev

- **[Vite](https://vite.dev/)** — Next generation frontend tooling

- **[Tailwind CSS](https://tailwindcss.com/)** — Utility-first CSS framework    "http://localhost:5173",



---    "http://localhost:5174",│   │   │   ├── UploadSection.jsx    # File upload interface



**Made with care by the LogSage Team**    "http://localhost:3000",



Star us on GitHub if you find this useful!]│   │   │   ├── Dashboard.jsx        # Main dashboard view#### 2. **Start Backend Server**```


```

│   │   │   ├── LogView.jsx          # Parsed log viewer

---

│   │   │   ├── AnomalyPanel.jsx     # Anomaly detection panel🌐 Frontend runs on: **http://localhost:5173**

## API Endpoints

│   │   │   └── SummaryPanel.jsx     # AI insights panel

| Method | Endpoint          | Description                          |

|--------|-------------------|--------------------------------------|│   │   ├── services/```bash

| GET    | `/api/health`     | Check API status & Gemini config    |

| POST   | `/api/upload`     | Upload & analyze log files          |│   │   │   └── api.js               # Backend API service

| GET    | `/api/logs`       | Retrieve parsed log entries         |

| GET    | `/api/anomalies`  | Get detected anomalies              |│   │   ├── App.jsx                  # Main applicationcd log-sage-demo-main### Or Use Startup Script (Windows)

| GET    | `/api/summary`    | Get AI-generated summary            |

│   │   └── index.css                # Global styles

### Example: Upload Logs

│   ├── public/```powershell

```bash

curl -X POST http://localhost:8000/api/upload \│   │   ├── assets/                  # Images & logos

  -F "file=@/path/to/your/logfile.txt"

```│   │   └── fonts/                   # Typography files# Install Python dependencies.\start-logsage.ps1



### Example Response│   ├── package.json



```json│   └── vite.config.jspip install -r requirements.txt```

{

  "stats": {│

    "total_logs": 245,

    "pattern_count": 18,├── log-sage-demo-main/               # Backend Application

    "anomaly_count": 3,

    "health_score": 94│   ├── api.py                       # FastAPI server & endpoints

  },

  "anomalies": [│   ├── src/# Start FastAPI server---

    {

      "pattern": "ERROR Failed to connect to database",│   │   ├── custom/

      "count": 2,

      "severity": "high"│   │   │   ├── config.py            # Configuration (API keys)python api.py

    }

  ],│   │   │   ├── enhanced_parser.py   # Main log parser (Drain3)

  "summary": "Your system is mostly healthy with 3 anomalies detected...",

  "logs": [...]│   │   │   ├── llm_analyzer.py      # Gemini AI integration```## 📁 Project Structure

}

```│   │   │   └── dlt_parser.py        # DLT format parser



Full interactive API documentation available at **http://localhost:8000/docs** when the backend is running.│   │   └── external/                # External dependencies



---│   ├── data/                        # Sample log files (optional)



## Design System│   ├── other/                       # Drain3 state persistence✅ Backend will be running at: **http://localhost:8000**  ```



### Color Palette│   └── requirements.txt             # Python dependencies



| Color         | Hex Code  | Usage                    |│📖 API Docs available at: **http://localhost:8000/docs**Logsage-Acsia/

|---------------|-----------|--------------------------|

| Olive Green   | `#154001` | Primary brand color      |├── CabinetGrotesk_Complete/         # Font files

| Gold          | `#877C46` | Secondary accents        |

| Cream         | `#F2EDE4` | Background               |└── README.md                        # This file├── LogSage/                      # Frontend (React + Vite + Tailwind)

| Deep Green    | `#0F1609` | Text & headers           |

| Taupe         | `#A09D8F` | Muted elements           |```



### Typography#### 3. **Start Frontend**│   ├── src/



- **Headings**: Cabinet Grotesk (100-900 weights)---

- **Body Text**: Happy Times (Regular, Bold, Italic)

- **Code**: System monospace fonts│   │   ├── components/           # UI Components



---## How to Use



## Tech Stack```bash│   │   ├── services/             # API Service



### Frontend### 1. Upload Logs

- **React** 19.1.1 — UI library

- **Vite** 7.1.7 — Build tool & dev server- Drag and drop a `.log` or `.txt` file onto the upload areacd LogSage│   │   └── App.jsx              # Main Application

- **Tailwind CSS** v4.1.16 — Utility-first CSS

- **Lucide React** — Icon library- Or click "Browse Files" to select from your computer



### Backend│   └── public/

- **FastAPI** — Modern Python web framework

- **Uvicorn** — ASGI server with auto-reload### 2. Automatic Analysis

- **Drain3** — Log clustering & pattern extraction

- **Google Generative AI** — Gemini API integration- Drain3 parses and clusters log patterns# Install Node dependencies│       ├── assets/              # Images & Logos

- **Python-multipart** — File upload handling

- Gemini AI analyzes patterns and generates insights

### Analysis

- **Drain3 Algorithm** — Efficient log parsing and clustering- Results displayed in secondsnpm install│       └── fonts/               # Typography Files

- **Gemini 1.5 Flash** — Natural language insights

- **Pattern Recognition** — Frequency-based anomaly detection



---### 3. Explore Dashboard│



## Troubleshooting- **Stats Overview**: Total logs, patterns detected, anomalies found



### Backend Won't Start- **Log View**: Browse all parsed log entries with timestamps and levels# Start development server├── log-sage-demo-main/           # Backend (FastAPI + Drain3 + Gemini)



**Problem**: `ModuleNotFoundError` or dependency issues- **Anomaly Panel**: View detected rare patterns and potential issues



**Solution**:- **AI Summary**: Get natural language insights and recommendationsnpm run dev│   ├── api.py                   # FastAPI Server

```bash

cd backend

pip install -r requirements.txt --upgrade

python api.py### 4. Filter & Investigate```│   ├── src/custom/

```

- Filter logs by level (ERROR, WARN, INFO, DEBUG)

**Problem**: Port 8000 already in use

- Review anomaly patterns│   │   ├── config.py            # Configuration

**Solution**:

```bash- Export data for further analysis

# Find and kill the process using port 8000

netstat -ano | findstr :8000✅ Frontend will be running at: **http://localhost:5174**│   │   ├── enhanced_parser.py   # Log Parser

taskkill /PID <process_id> /F

```---



### Frontend Connection Issues│   │   └── llm_analyzer.py      # AI Analysis



**Problem**: "Failed to fetch" or CORS errors## Configuration



**Solution**:#### 4. **Open in Browser**│   └── data/                    # Sample Logs

1. Ensure backend is running on port 8000

2. Check CORS settings in `backend/api.py`### Backend Configuration

3. Verify `API_BASE_URL` in `src/services/api.js`

4. Clear browser cache and reload│



### No AI Insights Generated**File**: `log-sage-demo-main/src/custom/config.py`



**Problem**: Empty AI summary or errors in backend logsNavigate to **http://localhost:5174** and start uploading log files!├── SETUP_GUIDE.md               # Detailed Setup Instructions



**Solution**:```python

1. Add valid Gemini API key to `backend/src/custom/config.py`

2. Test key at [Google AI Studio](https://makersuite.google.com/app/apikey)# API Keys├── INTEGRATION_COMPLETE.md      # Integration Documentation

3. Check backend terminal for detailed error messages

4. Ensure `use_llm=True` in parser initialization (default)GEMINI_API_KEY = "your-gemini-api-key"       # Required for AI insights



### Upload Fails---└── start-logsage.ps1            # Windows Startup Script



**Problem**: 500 Internal Server Error on upload# Analysis Parameters



**Solution**:RARE_PATTERN_THRESHOLD = 2                    # Min count for normal patterns```

1. Check file format (must be `.log` or `.txt`)

2. Ensure file size is reasonable (<10MB recommended)FREQUENCY_THRESHOLD = 0.05                    # 5% frequency threshold

3. Create `other/` directory in `backend/`

4. Check backend terminal for detailed stack traceMAX_CHILD_NODES = 100                         # Drain3 tree depth## 📁 Project Structure



### Missing Drain3 State Directory```



**Problem**: `FileNotFoundError: [Errno 2] No such file or directory: 'other'`---



**Solution**:### Frontend Configuration

```bash

cd backend```

mkdir other

```**File**: `LogSage/src/services/api.js`



---Logsage-Acsia/## 🎯 Usage



## Advanced Usage```javascript



### Standalone Parser Testingconst API_BASE_URL = 'http://localhost:8000';  // Backend URL│



You can test the parsers directly from command line:```



```bash├── LogSage/                          # Frontend Application1. **Upload Logs** - Drag & drop or browse for `.log` or `.txt` files

# Generic log parser

cd backend### CORS Configuration

python -m src.custom.enhanced_parser /path/to/logfile.txt

│   ├── src/2. **Automatic Analysis** - Drain3 parses patterns, Gemini generates insights

# DLT automotive logs

python -m src.custom.dlt_parser /path/to/dlt_logs.csv**File**: `log-sage-demo-main/api.py`

```

│   │   ├── components/               # React UI Components3. **View Dashboard** - See stats, anomalies, and AI recommendations

### Custom Configuration

```python

Adjust Drain3 sensitivity:

origins = [│   │   │   ├── Header.jsx           # Navigation header4. **Filter & Explore** - Drill down by log level (ERROR, WARN, INFO)

```python

# backend/src/custom/config.py    "http://localhost:5173",

RARE_PATTERN_THRESHOLD = 5        # Higher = fewer anomalies detected

FREQUENCY_THRESHOLD = 0.10        # 10% threshold for rare patterns    "http://localhost:5174",│   │   │   ├── UploadSection.jsx    # File upload interface

```

    "http://localhost:3000",

### Building for Production

]│   │   │   ├── Dashboard.jsx        # Main dashboard view---

```bash

# Build frontend (from root)```

npm run build

│   │   │   ├── LogView.jsx          # Parsed log viewer

# Serve static files (from dist/)

# Configure your web server to proxy API requests to :8000---

```

│   │   │   ├── AnomalyPanel.jsx     # Anomaly detection panel## 🔧 Configuration

---

## API Endpoints

## Development

│   │   │   └── SummaryPanel.jsx     # AI insights panel

### Run in Development Mode

| Method | Endpoint          | Description                          |

**Terminal 1** (Backend with auto-reload):

```bash|--------|-------------------|--------------------------------------|│   │   ├── services/### Backend (`log-sage-demo-main/src/custom/config.py`)

cd backend

python api.py| GET    | `/api/health`     | Check API status & Gemini config    |

```

| POST   | `/api/upload`     | Upload & analyze log files          |│   │   │   └── api.js               # Backend API service```python

**Terminal 2** (Frontend with HMR - from root):

```bash| GET    | `/api/logs`       | Retrieve parsed log entries         |

npm run dev

```| GET    | `/api/anomalies`  | Get detected anomalies              |│   │   ├── App.jsx                  # Main applicationGEMINI_API_KEY = "your-key"              # Required



### Code Structure| GET    | `/api/summary`    | Get AI-generated summary            |



- **Frontend State**: React `useState` for `analysisData` and `apiStatus`│   │   └── index.css                # Global stylesRARE_PATTERN_THRESHOLD = 2               # Anomaly detection sensitivity

- **API Communication**: Centralized in `src/services/api.js`

- **Backend Processing**: Upload → Save temp file → Drain3 parse → Gemini analysis → JSON response### Example: Upload Logs

- **Error Handling**: Try-catch blocks with user-friendly messages

│   ├── public/FREQUENCY_THRESHOLD = 0.05               # Pattern frequency (5%)

---

```bash

## Sample Data

curl -X POST http://localhost:8000/api/upload \│   │   ├── assets/                  # Images & logos```

Sample log files are available in `backend/data/` for testing:

  -F "file=@/path/to/your/logfile.txt"

- **`sample_logs.txt`** — 50 realistic application log entries

- Add your own sample files here for quick testing```│   │   └── fonts/                   # Typography files



**Note**: The data directory is optional. The application now works entirely through the upload interface.



---### Example Response│   ├── package.json### Frontend (`LogSage/src/services/api.js`)



## Contributing



We welcome contributions! Here's how to get started:```json│   └── vite.config.js```javascript



1. **Fork the repository**{

2. **Create a feature branch**: `git checkout -b feature/amazing-feature`

3. **Make your changes** and test thoroughly  "stats": {│const API_BASE_URL = 'http://localhost:8000';  # Backend URL

4. **Commit your changes**: `git commit -m 'Add amazing feature'`

5. **Push to branch**: `git push origin feature/amazing-feature`    "total_logs": 245,

6. **Open a Pull Request**

    "pattern_count": 18,├── log-sage-demo-main/               # Backend Application```

### Development Guidelines

    "anomaly_count": 3,

- Follow existing code style (ESLint for JS, PEP 8 for Python)

- Add comments for complex logic    "health_score": 94│   ├── api.py                       # FastAPI server & endpoints

- Test your changes with multiple log files

- Update documentation as needed  },



---  "anomalies": [│   ├── src/---



## License    {



This project is licensed under the **MIT License**.      "pattern": "ERROR Failed to connect to database",│   │   ├── custom/



```      "count": 2,

MIT License

      "severity": "high"│   │   │   ├── config.py            # Configuration (API keys)## 📚 API Endpoints

Copyright (c) 2025 LogSage Team

    }

Permission is hereby granted, free of charge, to any person obtaining a copy

of this software and associated documentation files (the "Software"), to deal  ],│   │   │   ├── enhanced_parser.py   # Main log parser (Drain3)

in the Software without restriction, including without limitation the rights

to use, copy, modify, merge, publish, distribute, sublicense, and/or sell  "summary": "Your system is mostly healthy with 3 anomalies detected...",

copies of the Software, and to permit persons to whom the Software is

furnished to do so, subject to the following conditions:  "logs": [...]│   │   │   ├── llm_analyzer.py      # Gemini AI integration| Method | Endpoint | Description |



The above copyright notice and this permission notice shall be included in all}

copies or substantial portions of the Software.

```│   │   │   └── dlt_parser.py        # DLT format parser|--------|----------|-------------|

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR

IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,

FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE

AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHERFull interactive API documentation available at **http://localhost:8000/docs** when the backend is running.│   │   └── external/                # External dependencies| GET | `/api/health` | Check API & Gemini status |

LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,

OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE

SOFTWARE.

```---│   ├── data/                        # Sample log files (optional)| POST | `/api/upload` | Upload & analyze logs |



---



## Acknowledgments## Design System│   ├── other/                       # Drain3 state persistence| GET | `/api/logs` | Get parsed log entries |



- **[Drain3](https://github.com/logpai/Drain3)** — Efficient log parsing algorithm by IBM Research

- **[Google Gemini](https://ai.google.dev/)** — AI-powered natural language insights

- **[FastAPI](https://fastapi.tiangolo.com/)** — Modern, fast Python web framework### Color Palette│   └── requirements.txt             # Python dependencies| GET | `/api/anomalies` | Get detected anomalies |

- **[React](https://react.dev/)** — Declarative UI library

- **[Vite](https://vite.dev/)** — Next generation frontend tooling

- **[Tailwind CSS](https://tailwindcss.com/)** — Utility-first CSS framework

| Color         | Hex Code  | Usage                    |│| GET | `/api/summary` | Get AI-generated summary |

Special thanks to the open-source community for making projects like this possible!

|---------------|-----------|--------------------------|

---

| Olive Green   | `#154001` | Primary brand color      |├── CabinetGrotesk_Complete/         # Font files

## Support & Contact

| Gold          | `#877C46` | Secondary accents        |

- **GitHub**: [@Asterisk-Hunter/LogSage](https://github.com/Asterisk-Hunter/LogSage)

- **Issues**: [Report a bug](https://github.com/Asterisk-Hunter/LogSage/issues)| Cream         | `#F2EDE4` | Background               |└── README.md                        # This fileFull API docs: **http://localhost:8000/docs** (when running)

- **Discussions**: [Ask questions](https://github.com/Asterisk-Hunter/LogSage/discussions)

- **Email**: support@logsage.dev| Deep Green    | `#0F1609` | Text & headers           |



---| Taupe         | `#A09D8F` | Muted elements           |```



## Roadmap



### Upcoming Features### Typography---

- Multi-file batch processing

- Export reports to PDF/JSON

- Real-time log streaming support

- Docker containerization- **Headings**: Cabinet Grotesk (100-900 weights)---

- Cloud deployment guides (AWS, Azure, GCP)

- Authentication & user management- **Body Text**: Happy Times (Regular, Bold, Italic)

- Historical analysis & trends

- Custom alert rules- **Code**: System monospace fonts## 🎨 Design System

- Slack/Email notifications

- Enhanced DLT automotive log support



------## 🎯 How to Use



**Made with care by the LogSage Team**



Star us on GitHub if you find this useful!## Tech Stack### Color Palette




### Frontend### 1. **Upload Logs**- **Olive/Primary**: `#154001`

- **React** 19.1.1 — UI library

- **Vite** 7.1.7 — Build tool & dev server- Drag and drop a `.log` or `.txt` file onto the upload area- **Gold/Secondary**: `#877C46`

- **Tailwind CSS** v4.1.16 — Utility-first CSS

- **Lucide React** — Icon library- Or click "Browse Files" to select from your computer- **Background**: `#F2EDE4`



### Backend- **Deep Green**: `#0F1609`

- **FastAPI** — Modern Python web framework

- **Uvicorn** — ASGI server with auto-reload### 2. **Automatic Analysis**- **Taupe**: `#A09D8F`

- **Drain3** — Log clustering & pattern extraction

- **Google Generative AI** — Gemini API integration- Drain3 parses and clusters log patterns

- **Python-multipart** — File upload handling

- Gemini AI analyzes patterns and generates insights### Typography

### Analysis

- **Drain3 Algorithm** — Efficient log parsing and clustering- Results displayed in seconds- **Headings**: Cabinet Grotesk

- **Gemini 1.5 Flash** — Natural language insights

- **Pattern Recognition** — Frequency-based anomaly detection- **Body**: Happy Times



---### 3. **Explore Dashboard**



## Troubleshooting- **Stats Overview**: Total logs, patterns detected, anomalies found---



### Backend Won't Start- **Log View**: Browse all parsed log entries with timestamps and levels



**Problem**: `ModuleNotFoundError` or dependency issues- **Anomaly Panel**: View detected rare patterns and potential issues## 🛠️ Tech Stack



**Solution**:- **AI Summary**: Get natural language insights and recommendations

```bash

cd log-sage-demo-main### Frontend

pip install -r requirements.txt --upgrade

python api.py### 4. **Filter & Investigate**- React 19.1.1

```

- Filter logs by level (ERROR, WARN, INFO, DEBUG)- Vite 7.1.7

**Problem**: Port 8000 already in use

- Review anomaly patterns- Tailwind CSS v4.1.16

**Solution**:

```bash- Export data for further analysis- shadcn/ui components

# Find and kill the process using port 8000

netstat -ano | findstr :8000

taskkill /PID <process_id> /F

```---### Backend



### Frontend Connection Issues- FastAPI (Python)



**Problem**: "Failed to fetch" or CORS errors## 🔧 Configuration- Drain3 (log clustering)



**Solution**:- Google Gemini AI

1. Ensure backend is running on port 8000

2. Check CORS settings in `api.py`### Backend Configuration- Uvicorn (ASGI server)

3. Verify `API_BASE_URL` in `src/services/api.js`

4. Clear browser cache and reload



### No AI Insights Generated**File**: `log-sage-demo-main/src/custom/config.py`---



**Problem**: Empty AI summary or errors in backend logs



**Solution**:```python## 📖 Documentation

1. Add valid Gemini API key to `config.py`

2. Test key at [Google AI Studio](https://makersuite.google.com/app/apikey)# API Keys

3. Check backend terminal for detailed error messages

4. Ensure `use_llm=True` in parser initialization (default)GEMINI_API_KEY = "your-gemini-api-key"       # Required for AI insights- **[Setup Guide](SETUP_GUIDE.md)** - Detailed installation instructions



### Upload Fails- **[API Documentation](log-sage-demo-main/API_README.md)** - Backend API reference



**Problem**: 500 Internal Server Error on upload# Analysis Parameters- **[Integration Guide](INTEGRATION_COMPLETE.md)** - Full integration details



**Solution**:RARE_PATTERN_THRESHOLD = 2                    # Min count for normal patterns

1. Check file format (must be `.log` or `.txt`)

2. Ensure file size is reasonable (<10MB recommended)FREQUENCY_THRESHOLD = 0.05                    # 5% frequency threshold---

3. Create `other/` directory in `log-sage-demo-main/`

4. Check backend terminal for detailed stack traceMAX_CHILD_NODES = 100                         # Drain3 tree depth



### Missing Drain3 State Directory```## 🐛 Troubleshooting



**Problem**: `FileNotFoundError: [Errno 2] No such file or directory: 'other'`



**Solution**:### Frontend Configuration### Backend won't start

```bash

cd log-sage-demo-main- Install dependencies: `pip install -r requirements.txt`

mkdir other

```**File**: `LogSage/src/services/api.js`- Check Python version: `python --version` (need 3.8+)



---- Verify port 8000 is available



## Advanced Usage```javascript



### Standalone Parser Testingconst API_BASE_URL = 'http://localhost:8000';  // Backend URL### Frontend can't connect



You can test the parsers directly from command line:```- Start backend first



```bash- Check CORS settings in `api.py`

# Generic log parser

cd log-sage-demo-main### CORS Configuration- Verify API_BASE_URL in `src/services/api.js`

python -m src.custom.enhanced_parser /path/to/logfile.txt



# DLT automotive logs

python -m src.custom.dlt_parser /path/to/dlt_logs.csv**File**: `log-sage-demo-main/api.py`### No AI insights

```

- Configure Gemini API key in `config.py`

### Custom Configuration

```python- Check key validity at [AI Studio](https://makersuite.google.com/app/apikey)

Adjust Drain3 sensitivity:

origins = [- View backend terminal for error messages

```python

# config.py    "http://localhost:5173",

RARE_PATTERN_THRESHOLD = 5        # Higher = fewer anomalies detected

FREQUENCY_THRESHOLD = 0.10        # 10% threshold for rare patterns    "http://localhost:5174",### Upload fails

```

    "http://localhost:3000",- Use `.log` or `.txt` files only

### Building for Production

]- Check file isn't too large (>10MB)

```bash

# Build frontend```- View backend terminal for detailed errors

cd LogSage

npm run build



# Serve static files (frontend dist/)------

# Configure your web server to proxy API requests to :8000

```



---## 📚 API Endpoints## 🚧 Development



## Development



### Run in Development Mode| Method | Endpoint          | Description                          |### Run in Development Mode



**Terminal 1** (Backend with auto-reload):|--------|-------------------|--------------------------------------|```bash

```bash

cd log-sage-demo-main| GET    | `/api/health`     | Check API status & Gemini config    |# Backend with auto-reload

python api.py

```| POST   | `/api/upload`     | Upload & analyze log files          |cd log-sage-demo-main



**Terminal 2** (Frontend with HMR):| GET    | `/api/logs`       | Retrieve parsed log entries         |python api.py

```bash

cd LogSage| GET    | `/api/anomalies`  | Get detected anomalies              |

npm run dev

```| GET    | `/api/summary`    | Get AI-generated summary            |# Frontend with hot module replacement



### Code Structurecd LogSage



- **Frontend State**: React `useState` for `analysisData` and `apiStatus`### Example: Upload Logsnpm run dev

- **API Communication**: Centralized in `services/api.js`

- **Backend Processing**: Upload → Save temp file → Drain3 parse → Gemini analysis → JSON response```

- **Error Handling**: Try-catch blocks with user-friendly messages

```bash

---

curl -X POST http://localhost:8000/api/upload \### Build for Production

## Sample Data

  -F "file=@/path/to/your/logfile.txt"```bash

Sample log files are available in `log-sage-demo-main/data/` for testing:

```cd LogSage

- **`sample_logs.txt`** — 50 realistic application log entries

- Add your own sample files here for quick testingnpm run build



**Note**: The data directory is optional. The application now works entirely through the upload interface.### Example Response```



---



## Contributing```json---



We welcome contributions! Here's how to get started:{



1. **Fork the repository**  "stats": {## 📝 Sample Data

2. **Create a feature branch**: `git checkout -b feature/amazing-feature`

3. **Make your changes** and test thoroughly    "total_logs": 245,

4. **Commit your changes**: `git commit -m 'Add amazing feature'`

5. **Push to branch**: `git push origin feature/amazing-feature`    "pattern_count": 18,Sample log files available in `log-sage-demo-main/data/` for testing:

6. **Open a Pull Request**

    "anomaly_count": 3,- `logs.txt` - Generic application logs

### Development Guidelines

    "health_score": 94- `dlt_logs.csv` - Automotive DLT format logs

- Follow existing code style (ESLint for JS, PEP 8 for Python)

- Add comments for complex logic  },

- Test your changes with multiple log files

- Update documentation as needed  "anomalies": [---



---    {



## License      "pattern": "ERROR Failed to connect to database",## 🤝 Contributing



This project is licensed under the **MIT License**.      "count": 2,



```      "severity": "high"1. Fork the repository

MIT License

    }2. Create feature branch: `git checkout -b feature-name`

Copyright (c) 2025 LogSage Team

  ],3. Commit changes: `git commit -m 'Add feature'`

Permission is hereby granted, free of charge, to any person obtaining a copy

of this software and associated documentation files (the "Software"), to deal  "summary": "Your system is mostly healthy with 3 anomalies detected...",4. Push to branch: `git push origin feature-name`

in the Software without restriction, including without limitation the rights

to use, copy, modify, merge, publish, distribute, sublicense, and/or sell  "logs": [...]5. Open pull request

copies of the Software, and to permit persons to whom the Software is

furnished to do so, subject to the following conditions:}



The above copyright notice and this permission notice shall be included in all```---

copies or substantial portions of the Software.



THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR

IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,Full interactive API documentation available at **http://localhost:8000/docs** when the backend is running.## 📄 License

FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE

AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER

LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,

OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE---This project is licensed under the MIT License.

SOFTWARE.

```



---## 🎨 Design System---



## Acknowledgments



- **[Drain3](https://github.com/logpai/Drain3)** — Efficient log parsing algorithm by IBM Research### Color Palette## 🙏 Acknowledgments

- **[Google Gemini](https://ai.google.dev/)** — AI-powered natural language insights

- **[FastAPI](https://fastapi.tiangolo.com/)** — Modern, fast Python web framework

- **[React](https://react.dev/)** — Declarative UI library

- **[Vite](https://vite.dev/)** — Next generation frontend tooling| Color         | Hex Code  | Usage                    |- **Drain3** - Efficient log parsing algorithm

- **[Tailwind CSS](https://tailwindcss.com/)** — Utility-first CSS framework

|---------------|-----------|--------------------------|- **Google Gemini** - AI-powered insights

Special thanks to the open-source community for making projects like this possible!

| Olive Green   | `#154001` | Primary brand color      |- **FastAPI** - Modern Python web framework

---

| Gold          | `#877C46` | Secondary accents        |- **React & Vite** - Fast frontend development

## Support & Contact

| Cream         | `#F2EDE4` | Background               |

- **GitHub**: [@Asterisk-Hunter/LogSage](https://github.com/Asterisk-Hunter/LogSage)

- **Issues**: [Report a bug](https://github.com/Asterisk-Hunter/LogSage/issues)| Deep Green    | `#0F1609` | Text & headers           |---

- **Discussions**: [Ask questions](https://github.com/Asterisk-Hunter/LogSage/discussions)

- **Email**: support@logsage.dev| Taupe         | `#A09D8F` | Muted elements           |



---**Made with ❤️ by the LogSage Team**



## Roadmap### Typography



### Upcoming Features🌐 [GitHub](https://github.com/Asterisk-Hunter/LogSage) | 📧 [Contact](mailto:support@logsage.dev)

- Multi-file batch processing

- Export reports to PDF/JSON- **Headings**: Cabinet Grotesk (100-900 weights)

- Real-time log streaming support- **Body Text**: Happy Times (Regular, Bold, Italic)

- Docker containerization- **Code**: System monospace fonts

- Cloud deployment guides (AWS, Azure, GCP)

- Authentication & user management---

- Historical analysis & trends

- Custom alert rules## 🛠️ Tech Stack

- Slack/Email notifications

- Enhanced DLT automotive log support### Frontend

- **React** 19.1.1 - UI library

---- **Vite** 7.1.7 - Build tool & dev server

- **Tailwind CSS** v4.1.16 - Utility-first CSS

**Made with care by the LogSage Team**- **Lucide React** - Icon library



Star us on GitHub if you find this useful!### Backend

- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server with auto-reload
- **Drain3** - Log clustering & pattern extraction
- **Google Generative AI** - Gemini API integration
- **Python-multipart** - File upload handling

### Analysis
- **Drain3 Algorithm** - Efficient log parsing and clustering
- **Gemini 1.5 Flash** - Natural language insights
- **Pattern Recognition** - Frequency-based anomaly detection

---

## 🐛 Troubleshooting

### Backend Won't Start

**Problem**: `ModuleNotFoundError` or dependency issues

**Solution**:
```bash
cd log-sage-demo-main
pip install -r requirements.txt --upgrade
python api.py
```

**Problem**: Port 8000 already in use

**Solution**:
```bash
# Find and kill the process using port 8000
netstat -ano | findstr :8000
taskkill /PID <process_id> /F
```

### Frontend Connection Issues

**Problem**: "Failed to fetch" or CORS errors

**Solution**:
1. Ensure backend is running on port 8000
2. Check CORS settings in `api.py`
3. Verify `API_BASE_URL` in `src/services/api.js`
4. Clear browser cache and reload

### No AI Insights Generated

**Problem**: Empty AI summary or errors in backend logs

**Solution**:
1. Add valid Gemini API key to `config.py`
2. Test key at [Google AI Studio](https://makersuite.google.com/app/apikey)
3. Check backend terminal for detailed error messages
4. Ensure `use_llm=True` in parser initialization (default)

### Upload Fails

**Problem**: 500 Internal Server Error on upload

**Solution**:
1. Check file format (must be `.log` or `.txt`)
2. Ensure file size is reasonable (<10MB recommended)
3. Create `other/` directory in `log-sage-demo-main/`
4. Check backend terminal for detailed stack trace

### Missing Drain3 State Directory

**Problem**: `FileNotFoundError: [Errno 2] No such file or directory: 'other'`

**Solution**:
```bash
cd log-sage-demo-main
mkdir other
```

---

## 📖 Advanced Usage

### Standalone Parser Testing

You can test the parsers directly from command line:

```bash
# Generic log parser
cd log-sage-demo-main
python -m src.custom.enhanced_parser /path/to/logfile.txt

# DLT automotive logs
python -m src.custom.dlt_parser /path/to/dlt_logs.csv
```

### Custom Configuration

Adjust Drain3 sensitivity:

```python
# config.py
RARE_PATTERN_THRESHOLD = 5        # Higher = fewer anomalies detected
FREQUENCY_THRESHOLD = 0.10        # 10% threshold for rare patterns
```

### Building for Production

```bash
# Build frontend
cd LogSage
npm run build

# Serve static files (frontend dist/)
# Configure your web server to proxy API requests to :8000
```

---

## 🚧 Development

### Run in Development Mode

**Terminal 1** (Backend with auto-reload):
```bash
cd log-sage-demo-main
python api.py
```

**Terminal 2** (Frontend with HMR):
```bash
cd LogSage
npm run dev
```

### Code Structure

- **Frontend State**: React `useState` for `analysisData` and `apiStatus`
- **API Communication**: Centralized in `services/api.js`
- **Backend Processing**: Upload → Save temp file → Drain3 parse → Gemini analysis → JSON response
- **Error Handling**: Try-catch blocks with user-friendly messages

---

## 📊 Sample Data

Sample log files are available in `log-sage-demo-main/data/` for testing:

- **`sample_logs.txt`** - 50 realistic application log entries
- Add your own sample files here for quick testing

**Note**: The data directory is optional. The application now works entirely through the upload interface.

---

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** and test thoroughly
4. **Commit your changes**: `git commit -m 'Add amazing feature'`
5. **Push to branch**: `git push origin feature/amazing-feature`
6. **Open a Pull Request**

### Development Guidelines

- Follow existing code style (ESLint for JS, PEP 8 for Python)
- Add comments for complex logic
- Test your changes with multiple log files
- Update documentation as needed

---

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2025 LogSage Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Acknowledgments

- **[Drain3](https://github.com/logpai/Drain3)** - Efficient log parsing algorithm by IBM Research
- **[Google Gemini](https://ai.google.dev/)** - AI-powered natural language insights
- **[FastAPI](https://fastapi.tiangolo.com/)** - Modern, fast Python web framework
- **[React](https://react.dev/)** - Declarative UI library
- **[Vite](https://vite.dev/)** - Next generation frontend tooling
- **[Tailwind CSS](https://tailwindcss.com/)** - Utility-first CSS framework

Special thanks to the open-source community for making projects like this possible!

---

## 📞 Support & Contact

- **GitHub**: [@Asterisk-Hunter/LogSage](https://github.com/Asterisk-Hunter/LogSage)
- **Issues**: [Report a bug](https://github.com/Asterisk-Hunter/LogSage/issues)
- **Discussions**: [Ask questions](https://github.com/Asterisk-Hunter/LogSage/discussions)
- **Email**: support@logsage.dev

---

## 🗺️ Roadmap

### Upcoming Features
- [ ] Multi-file batch processing
- [ ] Export reports to PDF/JSON
- [ ] Real-time log streaming support
- [ ] Docker containerization
- [ ] Cloud deployment guides (AWS, Azure, GCP)
- [ ] Authentication & user management
- [ ] Historical analysis & trends
- [ ] Custom alert rules
- [ ] Slack/Email notifications
- [ ] Enhanced DLT automotive log support

---

**Made with ❤️ by the LogSage Team**

⭐ Star us on GitHub if you find this useful!
