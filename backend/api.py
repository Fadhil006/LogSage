from fastapi import FastAPI, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import sys
from pathlib import Path
import tempfile
import os

sys.path.append(str(Path(__file__).parent / "src"))

from src.enhanced_parser import EnhancedLogParser
from src.config import GEMINI_API_KEY
from src.chroma_service import get_chroma_service

app = FastAPI(title="LogSage API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

analysis_store = {}
indexing_status = {"is_indexing": False, "progress": 0, "total": 0, "complete": False}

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

@app.get("/api/indexing-status")
async def get_indexing_status():
    """Get the current ChromaDB indexing status"""
    return indexing_status

def store_to_chromadb_background(parser):
    """Background task to store cluster metadata in ChromaDB"""
    global indexing_status
    try:
        clusters = list(parser.template_miner.drain.clusters)
        total_clusters = len(clusters)
        
        indexing_status = {
            "is_indexing": True,
            "progress": 0,
            "total": total_clusters,
            "complete": False
        }
        
        print(f"[ChromaDB] Starting background indexing of {total_clusters} clusters...")
        
        # Store cluster metadata in ChromaDB (FAST - no AI analysis yet)
        storage_result = parser.store_cluster_metadata()
        
        indexing_status = {
            "is_indexing": False,
            "progress": total_clusters,
            "total": total_clusters,
            "complete": True
        }
        
        print(f"[ChromaDB] ✓ Indexing complete! Stored {storage_result['clusters_stored']} cluster metadata entries")
        
    except Exception as e:
        print(f"[ChromaDB] Error during indexing: {str(e)}")
        indexing_status = {
            "is_indexing": False,
            "progress": 0,
            "total": 0,
            "complete": False,
            "error": str(e)
        }

@app.post("/api/upload")
async def upload_log(file: UploadFile = File(...), background_tasks: BackgroundTasks = None):
    if not file.filename.endswith(('.log', '.txt', '.csv')):
        raise HTTPException(status_code=400, detail="Only .log, .txt, and .csv files are supported")
    
    try:
        with tempfile.NamedTemporaryFile(mode='wb', delete=False, suffix='.log') as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_path = temp_file.name
        
        # Auto-detect format and use appropriate parser
        from src.format_detector import get_parser_for_file, is_dlt_format
        
        # Check filename first for "dlt" indicator (works for .txt, .log, .csv)
        filename_lower = file.filename.lower()
        if 'dlt' in filename_lower:
            print(f"🔍 Detected 'dlt' in filename: {file.filename}")
            # Do content-based detection to determine exact format
            is_dlt, format_type = is_dlt_format(temp_path)
            if is_dlt:
                print(f"   ✓ Confirmed DLT format: {format_type}")
            else:
                print(f"   ℹ No DLT structure detected, treating as DLT anyway based on filename")
                is_dlt = True
                format_type = "dlt_csv"  # Default assumption
            from src.dlt_parser import DLTLogParser
            parser = DLTLogParser(use_llm=False)
            detected_format = format_type
        else:
            is_dlt, format_type = is_dlt_format(temp_path)
            parser, detected_format = get_parser_for_file(temp_path, use_llm=False)
        
        # Parse based on detected format
        if is_dlt and format_type.startswith('dlt'):
            parser.parse_dlt_logs(temp_path)
        else:
            parser.parse_logs(temp_path)
        
        # Check if parsing was successful
        if parser.total_lines == 0:
            os.unlink(temp_path)
            raise HTTPException(
                status_code=400, 
                detail="No log lines could be parsed. Please check:\n"
                       "- For DLT files: Ensure CSV has columns: Timestamp, Index, ECU, Application ID, Log Message\n"
                       "- For text logs: Ensure file contains readable log entries\n"
                       "- File might be empty or in unsupported format"
            )
        
        analysis = parser.analyze_patterns()
        
        # Store parser in memory so we can analyze later
        analysis_store['_parser'] = parser
        
        # Start ChromaDB indexing in background
        background_tasks.add_task(store_to_chromadb_background, parser)
        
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
                anomaly_data = {
                    "id": cluster.cluster_id,
                    "template": cluster.get_template(),
                    "count": cluster.size,
                    "severity": "High" if cluster.size == 1 else "Medium" if cluster.size == 2 else "Low",
                    "frequency": round(frequency * 100, 2)
                }
                # Add DLT metadata if available
                if hasattr(parser, 'dlt_metadata') and cluster.cluster_id in parser.dlt_metadata:
                    dlt_info = parser.dlt_metadata[cluster.cluster_id]
                    anomaly_data["ecus"] = list(dlt_info.get('ecus', []))[:3]
                    anomaly_data["app_ids"] = list(dlt_info.get('app_ids', []))[:3]
                anomalies.append(anomaly_data)
        
        frequent_patterns = []
        for cluster in clusters_sorted[:10]:
            frequency = cluster.size / total_logs if total_logs > 0 else 0
            if frequency >= 0.05:
                pattern_data = {
                    "id": cluster.cluster_id,
                    "template": cluster.get_template(),
                    "count": cluster.size,
                    "frequency": round(frequency * 100, 2)
                }
                # Add DLT metadata if available
                if hasattr(parser, 'dlt_metadata') and cluster.cluster_id in parser.dlt_metadata:
                    dlt_info = parser.dlt_metadata[cluster.cluster_id]
                    pattern_data["ecus"] = list(dlt_info.get('ecus', []))[:3]
                    pattern_data["app_ids"] = list(dlt_info.get('app_ids', []))[:3]
                frequent_patterns.append(pattern_data)
        
        parsed_logs = []
        
        # Handle DLT logs differently - parse structure for display
        if hasattr(parser, 'dlt_metadata'):
            # DLT format - parse based on detected delimiter
            import csv
            from io import StringIO
            
            content_str = content.decode('utf-8', errors='ignore')
            lines = content_str.split('\n')[:100]
            
            # Detect delimiter from first line
            if lines and '||' in lines[0]:
                # Custom delimiter format
                for i, line in enumerate(lines):
                    if not line.strip():
                        continue
                    
                    parts = [p.strip() for p in line.split('||')]
                    if len(parts) >= 5:
                        timestamp = parts[0]
                        ecu = parts[2]
                        app_id = parts[3]
                        message = '||'.join(parts[4:])
                        
                        # Determine level from message content
                        level = "INFO"
                        message_upper = message.upper()
                        if "ERROR" in message_upper or "CRITICAL" in message_upper or "FATAL" in message_upper:
                            level = "ERROR"
                        elif "WARN" in message_upper or "WARNING" in message_upper:
                            level = "WARN"
                        elif "DEBUG" in message_upper:
                            level = "DEBUG"
                        
                        # Find the cluster_id for this log line
                        cluster_id = None
                        for cid, log_lines in parser.log_lines_by_cluster.items():
                            if message in log_lines:
                                cluster_id = cid
                                break
                        
                        parsed_logs.append({
                            "id": i + 1,
                            "timestamp": timestamp,
                            "level": level,
                            "message": message,
                            "cluster_id": cluster_id,
                            "ecu": ecu,
                            "app_id": app_id
                        })
            else:
                # CSV format with headers
                csv_reader = csv.DictReader(StringIO(content_str))
                
                for i, row in enumerate(csv_reader):
                    if i >= 100:  # Limit to first 100 logs
                        break
                    
                    timestamp = row.get('Timestamp', row.get('timestamp', row.get('Time', '')))
                    message = row.get('Log Message', row.get('message', row.get('Message', row.get('Payload', ''))))
                    ecu = row.get('ECU', row.get('ecu', ''))
                    app_id = row.get('Application ID', row.get('application_id', row.get('APID', '')))
                    
                    if not message:
                        continue
                    
                    # Determine level from message content
                    level = "INFO"
                    message_upper = message.upper()
                    if "ERROR" in message_upper or "CRITICAL" in message_upper or "FATAL" in message_upper:
                        level = "ERROR"
                    elif "WARN" in message_upper or "WARNING" in message_upper:
                        level = "WARN"
                    elif "DEBUG" in message_upper:
                        level = "DEBUG"
                    
                    # Find the cluster_id for this log line
                    cluster_id = None
                    for cid, log_lines in parser.log_lines_by_cluster.items():
                        if message in log_lines:
                            cluster_id = cid
                            break
                    
                    parsed_logs.append({
                        "id": i + 1,
                        "timestamp": timestamp,
                        "level": level,
                        "message": message,
                        "cluster_id": cluster_id,
                        "ecu": ecu,
                        "app_id": app_id
                    })
        else:
            # Standard text logs - original parsing logic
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
                    
                    # Find the cluster_id for this log line
                    cluster_id = None
                    for cid, log_lines in parser.log_lines_by_cluster.items():
                        if line.strip() in log_lines:
                            cluster_id = cid
                            break
                
                parsed_logs.append({
                    "id": i + 1,
                    "timestamp": timestamp,
                    "level": level,
                    "message": line.strip(),
                    "cluster_id": cluster_id  # Add cluster ID for AI insight fetching
                })
        
        ai_summary = f"Analyzed {total_logs} log entries and identified {len(anomalies)} anomalies across {total_patterns} distinct patterns."
        
        error_count = sum(1 for log in parsed_logs if log['level'] == 'ERROR')
        health_score = max(0, 100 - (error_count / len(parsed_logs) * 100)) if parsed_logs else 100
        
        result = {
            "success": True,
            "filename": file.filename,
            "format_detected": format_type,  # Show what format was detected
            "is_dlt": is_dlt,  # Flag for frontend to show DLT-specific features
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

@app.post("/api/analyze-clusters")
async def analyze_clusters():
    """
    Generate AI insights for all clusters using Gemini.
    This is called ON-DEMAND when user clicks "AI Summarize" button.
    Returns comprehensive AI analysis of all log clusters.
    """
    try:
        # Get the stored parser instance
        parser = analysis_store.get('_parser')
        if not parser:
            raise HTTPException(
                status_code=400, 
                detail="No logs have been uploaded yet. Please upload logs first."
            )
        
        print("\n[AI ANALYSIS] Starting on-demand Gemini analysis...")
        
        # Generate AI insights for all clusters
        insights_result = parser.generate_and_store_insights()
        
        print(f"[AI ANALYSIS] Complete! Generated {insights_result['insights_generated']} insights")
        
        # Fetch all insights from ChromaDB
        chroma_service = get_chroma_service()
        all_cluster_ids = chroma_service.get_all_cluster_ids()
        
        ai_insights = []
        for cluster_id in all_cluster_ids:
            insight = chroma_service.get_cluster_insight(cluster_id)
            if insight:
                ai_insights.append(insight)
        
        # Generate overall summary
        total_clusters = insights_result.get('total_clusters', 0)
        insights_generated = insights_result.get('insights_generated', 0)
        
        overall_summary = f"AI analysis complete! Analyzed {total_clusters} log patterns and generated {insights_generated} new insights using Gemini."
        
        return JSONResponse(content={
            "success": True,
            "ai_summary": overall_summary,
            "insights": ai_insights,
            "stats": {
                "total_clusters": total_clusters,
                "insights_generated": insights_generated,
                "insights_skipped": insights_result.get('insights_skipped', 0)
            }
        })
        
    except Exception as e:
        import traceback
        error_detail = f"Error analyzing clusters: {str(e)}\n{traceback.format_exc()}"
        print(error_detail)
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/cluster/{cluster_id}/insight")
async def get_cluster_insight(cluster_id: str):
    """
    Get AI-generated insight for a specific log cluster.
    
    Flow:
    1. Check ChromaDB for existing AI analysis
    2. If found and analyzed → return it
    3. If not analyzed or not found → generate with Gemini → store → return
    
    This provides on-demand, lazy AI analysis per cluster.
    """
    try:
        chroma_service = get_chroma_service()
        
        # First, check if we already have an AI-analyzed insight
        existing_insight = chroma_service.get_cluster_insight(cluster_id)
        
        # Check if it's been AI-analyzed (not just raw metadata)
        placeholder_texts = ["[Not yet analyzed", "[Waiting for AI"]
        is_analyzed = existing_insight and not any(
            ph in existing_insight.get("natural_language_explanation", "") 
            for ph in placeholder_texts
        )
        
        if is_analyzed:
            print(f"[CACHE HIT] Returning cached AI insight for cluster {cluster_id}")
            return JSONResponse(content={
                "success": True,
                "cluster_id": cluster_id,
                "insight": existing_insight,
                "cached": True
            })
        
        # Need to generate AI insight
        print(f"[CACHE MISS] Generating new AI insight for cluster {cluster_id}")
        
        # Get the stored parser to access cluster data
        parser = analysis_store.get('_parser')
        if not parser:
            return JSONResponse(
                status_code=404,
                content={
                    "success": False,
                    "message": "No parser instance found. Please upload logs first.",
                    "cluster_id": cluster_id
                }
            )
        
        # Find the cluster
        cluster = None
        for c in parser.template_miner.drain.clusters:
            if str(c.cluster_id) == cluster_id:
                cluster = c
                break
        
        if not cluster:
            return JSONResponse(
                status_code=404,
                content={
                    "success": False,
                    "message": f"Cluster {cluster_id} not found",
                    "cluster_id": cluster_id
                }
            )
        
        # Generate AI insight using Gemini
        from src.llm_analyzer import LLMLogAnalyzer
        llm_analyzer = LLMLogAnalyzer()
        
        template = cluster.get_template()
        sample_logs = parser.log_lines_by_cluster.get(int(cluster_id), [])[:5]
        
        print(f"[GEMINI] Analyzing cluster {cluster_id}: {template[:60]}...")
        
        insight_data = llm_analyzer.generate_cluster_insight(
            template, sample_logs, cluster_id
        )
        
        # Store the AI-analyzed insight in ChromaDB
        chroma_service.store_cluster_insight(
            cluster_id=cluster_id,
            cluster_template=template,
            natural_language_explanation=insight_data['explanation'],
            suggested_fix=insight_data['fix'],
            log_samples=sample_logs,
            metadata={
                "cluster_size": cluster.size,
                "percentage": (cluster.size / parser.total_lines * 100) if parser.total_lines > 0 else 0,
                "ai_analyzed": True
            }
        )
        
        print(f"[SUCCESS] Generated and stored AI insight for cluster {cluster_id}")
        
        # Return the newly generated insight
        return JSONResponse(content={
            "success": True,
            "cluster_id": cluster_id,
            "insight": {
                "cluster_id": cluster_id,
                "cluster_template": template,
                "natural_language_explanation": insight_data['explanation'],
                "suggested_fix": insight_data['fix'],
                "log_samples": sample_logs
            },
            "cached": False
        })
        
    except Exception as e:
        import traceback
        error_detail = f"Error fetching/generating insight: {str(e)}\n{traceback.format_exc()}"
        print(error_detail)
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting LogSage API server...")
    print("📝 Make sure to configure your Gemini API key in src/custom/config.py")
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
