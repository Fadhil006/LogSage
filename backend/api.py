from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import sys
from pathlib import Path
import tempfile
import os

sys.path.append(str(Path(__file__).parent / "src"))

from src.custom.enhanced_parser import EnhancedLogParser
from src.custom.config import GEMINI_API_KEY

app = FastAPI(title="LogSage API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

analysis_store = {}

@app.get("/")
async def root():
    return {"status": "ok", "message": "LogSage API is running"}

@app.get("/api/health")
async def health_check():
    gemini_configured = GEMINI_API_KEY and GEMINI_API_KEY != "YOUR_API_KEY_HERE"
    return {
        "status": "healthy",
        "gemini_configured": gemini_configured
    }

@app.post("/api/upload")
async def upload_log(file: UploadFile = File(...)):
    if not file.filename.endswith(('.log', '.txt')):
        raise HTTPException(status_code=400, detail="Only .log and .txt files are supported")
    
    try:
        with tempfile.NamedTemporaryFile(mode='wb', delete=False, suffix='.log') as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_path = temp_file.name
        
        parser = EnhancedLogParser(use_llm=False)
        parser.parse_logs(temp_path)
        analysis = parser.analyze_patterns()
        refined_clusters = {}
        
        clusters_sorted = sorted(
            parser.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        total_logs = parser.total_lines
        total_patterns = len(clusters_sorted)
        
        anomalies = []
        for cluster in clusters_sorted:
            frequency = cluster.size / total_logs if total_logs > 0 else 0
            if frequency < 0.05 or cluster.size <= 2:
                anomalies.append({
                    "id": cluster.cluster_id,
                    "template": cluster.get_template(),
                    "count": cluster.size,
                    "severity": "High" if cluster.size == 1 else "Medium" if cluster.size == 2 else "Low",
                    "frequency": round(frequency * 100, 2)
                })
        
        frequent_patterns = []
        for cluster in clusters_sorted[:10]:
            frequency = cluster.size / total_logs if total_logs > 0 else 0
            if frequency >= 0.05:
                frequent_patterns.append({
                    "id": cluster.cluster_id,
                    "template": cluster.get_template(),
                    "count": cluster.size,
                    "frequency": round(frequency * 100, 2)
                })
        
        parsed_logs = []
        sample_lines = content.decode('utf-8', errors='ignore').split('\n')[:100]
        for i, line in enumerate(sample_lines):
            if line.strip():
                parts = line.strip().split()
                timestamp = parts[0] if parts else ""
                level = "INFO"
                if "ERROR" in line.upper():
                    level = "ERROR"
                elif "WARN" in line.upper():
                    level = "WARN"
                elif "DEBUG" in line.upper():
                    level = "DEBUG"
                
                parsed_logs.append({
                    "id": i + 1,
                    "timestamp": timestamp,
                    "level": level,
                    "message": line.strip()
                })
        
        ai_summary = f"Analyzed {total_logs} log entries and identified {len(anomalies)} anomalies across {total_patterns} distinct patterns."
        
        error_count = sum(1 for log in parsed_logs if log['level'] == 'ERROR')
        health_score = max(0, 100 - (error_count / len(parsed_logs) * 100)) if parsed_logs else 100
        
        result = {
            "success": True,
            "filename": file.filename,
            "stats": {
                "total_logs": total_logs,
                "total_patterns": total_patterns,
                "anomaly_count": len(anomalies),
                "health_score": round(health_score, 1)
            },
            "anomalies": anomalies[:10],
            "frequent_patterns": frequent_patterns,
            "parsed_logs": parsed_logs,
            "ai_summary": ai_summary,
            "refined_clusters": refined_clusters
        }
        
        analysis_store[file.filename] = result
        os.unlink(temp_path)
        
        return JSONResponse(content=result)
    
    except Exception as e:
        import traceback
        error_detail = f"Error analyzing log: {str(e)}\n{traceback.format_exc()}"
        print(error_detail)
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/logs")
async def get_logs():
    if not analysis_store:
        return {"logs": [], "message": "No logs uploaded yet"}
    
    latest_analysis = list(analysis_store.values())[-1]
    return {
        "logs": latest_analysis.get("parsed_logs", []),
        "total": latest_analysis["stats"]["total_logs"]
    }

@app.get("/api/anomalies")
async def get_anomalies():
    if not analysis_store:
        return {"anomalies": [], "message": "No logs uploaded yet"}
    
    latest_analysis = list(analysis_store.values())[-1]
    return {
        "anomalies": latest_analysis.get("anomalies", []),
        "total": len(latest_analysis.get("anomalies", []))
    }

@app.get("/api/summary")
async def get_summary():
    if not analysis_store:
        return {"summary": "No logs analyzed yet", "message": "Please upload logs first"}
    
    latest_analysis = list(analysis_store.values())[-1]
    return {
        "summary": latest_analysis.get("ai_summary", ""),
        "stats": latest_analysis.get("stats", {})
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting LogSage API server...")
    print("📝 Make sure to configure your Gemini API key in src/custom/config.py")
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
