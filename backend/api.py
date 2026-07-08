from fastapi import FastAPI, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import sys
from pathlib import Path
import tempfile
import os

sys.path.append(str(Path(__file__).parent / "src"))

from src.enhanced_parser import EnhancedLogParser
from src.config import GEMINI_API_KEY
from src.chroma_service import get_chroma_service
from src.universal_log_processor import UniversalLogProcessor
from src.rca_engine import create_rca_engine
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="LogSage API", version="1.0.0")

cors_origins = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,http://localhost:5174,http://localhost:3000",
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Built frontend (vite build output at repo root)
DIST_DIR = Path(__file__).resolve().parent.parent / "dist"

analysis_store = {}
indexing_status = {"is_indexing": False, "progress": 0, "total": 0, "complete": False}

class RCARequest(BaseModel):
    cluster_id: str
    template: str
    log_samples: List[str]
    cluster_size: int
    frequency: float
    time_delta: Optional[float] = None
    message_length: Optional[int] = None
    error_density: float = 0.0

@app.get("/")
async def root():
    if (DIST_DIR / "index.html").exists():
        return FileResponse(DIST_DIR / "index.html")
    return {"status": "ok", "message": "LogSage API is running"}

@app.get("/api/health")
async def health_check():
    gemini_configured = bool(GEMINI_API_KEY and GEMINI_API_KEY != "YOUR_API_KEY_HERE")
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
        
        storage_result = parser.store_cluster_metadata()
        
        indexing_status = {
            "is_indexing": False,
            "progress": total_clusters,
            "total": total_clusters,
            "complete": True
        }
        
        print(f"[ChromaDB] Indexing complete! Stored {storage_result['clusters_stored']} cluster metadata entries")
        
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
        
        from src.format_detector import get_parser_for_file, is_dlt_format
        
        filename_lower = file.filename.lower()
        if 'dlt' in filename_lower:
            print(f"Detected 'dlt' in filename: {file.filename}")
            is_dlt, format_type = is_dlt_format(temp_path)
            if is_dlt:
                print(f"   Confirmed DLT format: {format_type}")
            else:
                print(f"   No DLT structure detected, treating as DLT anyway based on filename")
                is_dlt = True
                format_type = "dlt_csv"  # Default assumption
            from src.dlt_parser import DLTLogParser
            parser = DLTLogParser(use_llm=False)
            detected_format = format_type
        else:
            is_dlt, format_type = is_dlt_format(temp_path)
            parser, detected_format = get_parser_for_file(temp_path, use_llm=False)
        
        if is_dlt and format_type.startswith('dlt'):
            parser.parse_dlt_logs(temp_path)
        else:
            parser.parse_logs(temp_path)

        if parser.total_lines == 0 and is_dlt:
            print("[FALLBACK] DLT parsing produced no lines; retrying with standard text parser")
            parser = EnhancedLogParser(use_llm=False)
            parser.parse_logs(temp_path)
            is_dlt = False
            format_type = "text"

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
        
        analysis_store['_parser'] = parser
        
        background_tasks.add_task(store_to_chromadb_background, parser)
        
        refined_clusters = {}
        
        clusters_sorted = sorted(
            parser.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        total_logs_parsed = sum(cluster.size for cluster in clusters_sorted)
        total_logs = total_logs_parsed if total_logs_parsed > 0 else parser.total_lines
        total_patterns = len(clusters_sorted)
        
        print(f"\n[DEBUG] Total lines in file: {parser.total_lines}")
        print(f"[DEBUG] Total lines clustered: {total_logs_parsed}")
        print(f"[DEBUG] Using for frequency calculation: {total_logs}")
        
        from sklearn.ensemble import IsolationForest
        import numpy as np
        
        features_list = []
        cluster_data = []
        
        for cluster in clusters_sorted:
            frequency = cluster.size / total_logs if total_logs > 0 else 0
            template = cluster.get_template()
            
            features = [
                frequency * 100,  # Frequency percentage
                cluster.size,  # Cluster size
                len(template),  # Template length
                template.count('<*>'),  # Number of wildcards (variability)
                1 if any(err in template.lower() for err in ['error', 'fail', 'exception', 'critical']) else 0  # Error indicator
            ]
            
            features_list.append(features)
            cluster_data.append({
                "cluster": cluster,
                "frequency": frequency,
                "template": template
            })
        
        anomalies = []
        total_clusters = len(features_list)
        
        if total_clusters <= 10:
            contamination_rate = min(0.3, max(0.15, total_clusters / 40))  # 15-30%
        else:
            contamination_rate = 0.1
        
        if len(features_list) >= 3:
            features_array = np.array(features_list)
            
            from sklearn.preprocessing import StandardScaler
            scaler = StandardScaler()
            features_normalized = scaler.fit_transform(features_array)
            
            iso_forest = IsolationForest(
                contamination=contamination_rate,  # Dynamic based on dataset size
                random_state=42,
                n_estimators=100
            )
            predictions = iso_forest.fit_predict(features_normalized)
            anomaly_scores = iso_forest.decision_function(features_normalized)
            
            for idx, (pred, score, data) in enumerate(zip(predictions, anomaly_scores, cluster_data)):
                cluster = data["cluster"]
                frequency = data["frequency"]
                template = data["template"]
                
                is_ml_anomaly = (pred == -1)
                is_rare = (frequency < 0.02)  # Less than 2% (strict)
                is_very_small = (cluster.size == 1)  # Only singleton logs
                has_error_keywords = any(err in template.lower() for err in ['error', 'fail', 'exception', 'critical', 'fatal', 'crash'])
                has_unusual_patterns = (template.count('<*>') > 5)  # Very high variability
                
                if is_ml_anomaly or is_rare or has_error_keywords or is_very_small or has_unusual_patterns:
                    normalized_score = min(max((-score + 0.5) / 1.0, 0), 1)
                    
                    if has_error_keywords:
                        normalized_score = min(normalized_score + 0.2, 1.0)
                    if is_very_small:
                        normalized_score = min(normalized_score + 0.15, 1.0)
                    
                    if normalized_score > 0.75 or has_error_keywords:
                        severity = "High"
                    elif normalized_score > 0.5 or is_rare:
                        severity = "Medium"
                    else:
                        severity = "Low"
                    
                    anomaly_data = {
                        "id": cluster.cluster_id,
                        "template": template,
                        "count": cluster.size,
                        "severity": severity,
                        "frequency": round(frequency * 100, 2),
                        "anomaly_score": round(normalized_score, 3)
                    }
                    
                    if hasattr(parser, 'dlt_metadata') and cluster.cluster_id in parser.dlt_metadata:
                        dlt_info = parser.dlt_metadata[cluster.cluster_id]
                        anomaly_data["ecus"] = list(dlt_info.get('ecus', []))[:3]
                        anomaly_data["app_ids"] = list(dlt_info.get('app_ids', []))[:3]
                    
                    anomalies.append(anomaly_data)
        else:
            print("Not enough clusters for Isolation Forest, using frequency-based detection")
            for data in cluster_data:
                cluster = data["cluster"]
                frequency = data["frequency"]
                template = data["template"]
                
                has_critical_keywords = any(err in template.lower() for err in ['error', 'fail', 'exception', 'critical', 'fatal', 'crash'])
                
                if (frequency < 0.02 and cluster.size == 1) or has_critical_keywords:
                    anomaly_data = {
                        "id": cluster.cluster_id,
                        "template": template,
                        "count": cluster.size,
                        "severity": "High" if has_critical_keywords else "Medium",
                        "frequency": round(frequency * 100, 2)
                    }
                    
                    if hasattr(parser, 'dlt_metadata') and cluster.cluster_id in parser.dlt_metadata:
                        dlt_info = parser.dlt_metadata[cluster.cluster_id]
                        anomaly_data["ecus"] = list(dlt_info.get('ecus', []))[:3]
                        anomaly_data["app_ids"] = list(dlt_info.get('app_ids', []))[:3]
                    
                    anomalies.append(anomaly_data)
        
        print(f"Detected {len(anomalies)} anomalies using Isolation Forest")
        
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
                if hasattr(parser, 'dlt_metadata') and cluster.cluster_id in parser.dlt_metadata:
                    dlt_info = parser.dlt_metadata[cluster.cluster_id]
                    pattern_data["ecus"] = list(dlt_info.get('ecus', []))[:3]
                    pattern_data["app_ids"] = list(dlt_info.get('app_ids', []))[:3]
                frequent_patterns.append(pattern_data)
        
        from src.universal_log_processor import UniversalLogProcessor
        
        universal_processor = UniversalLogProcessor()
        universal_result = universal_processor.process_file(temp_path, file_type='auto')
        
        parsed_logs = []
        for i, log in enumerate(universal_result['logs'][:100]):  # Limit to first 100
            cluster_id = None
            for cid, log_lines in parser.log_lines_by_cluster.items():
                for cluster_line in log_lines:
                    if log['message'] in cluster_line or cluster_line in log['message']:
                        cluster_id = cid
                        break
                if cluster_id:
                    break
            
            log_entry = {
                "id": i + 1,
                "timestamp": log['timestamp'],
                "level": log['level'],
                "source": log['source'],
                "template": log['template'],
                "message": log['message'],
                "cluster_id": cluster_id
            }
            
            if hasattr(parser, 'dlt_metadata'):
                log_entry["ecu"] = log.get('source', '-')
                log_entry["app_id"] = '-'
            
            parsed_logs.append(log_entry)
        
        universal_summary = universal_result['summary']
        
        ai_summary = f"Analyzed {total_logs} log entries and identified {len(anomalies)} anomalies across {total_patterns} distinct patterns."
        
        error_count = sum(1 for log in parsed_logs if log['level'] == 'ERROR')
        critical_count = sum(1 for log in parsed_logs if log['level'] == 'CRITICAL' or 'FATAL' in log.get('message', '').upper())
        warning_count = sum(1 for log in parsed_logs if log['level'] == 'WARN' or log['level'] == 'WARNING')
        
        if parsed_logs and len(parsed_logs) > 0:
            error_ratio = error_count / len(parsed_logs)
            critical_ratio = critical_count / len(parsed_logs)
            warning_ratio = warning_count / len(parsed_logs)
            anomaly_ratio = len(anomalies) / total_patterns if total_patterns > 0 else 0
            
            health_score = 100.0
            health_score -= critical_ratio * 50  # Critical: -50% max impact
            health_score -= error_ratio * 30     # Errors: -30% max impact
            health_score -= anomaly_ratio * 15   # Anomalies: -15% max impact
            health_score -= warning_ratio * 5    # Warnings: -5% max impact
            
            high_severity_count = sum(1 for a in anomalies if a.get('severity') == 'High')
            if high_severity_count > 0:
                health_score -= (high_severity_count / len(anomalies)) * 10  # High severity anomalies: -10% max
            
            health_score = max(0, min(100, health_score))  # Clamp to 0-100
        else:
            health_score = 100
        
        result = {
            "success": True,
            "filename": file.filename,
            "format_detected": format_type,  # Show what format was detected
            "is_dlt": is_dlt,  # Flag for frontend to show DLT-specific features
            "stats": {
                "total_logs": total_logs,
                "total_patterns": total_patterns,
                "anomaly_count": len(anomalies),
                "health_score": round(health_score, 1),
                "error_count": error_count,
                "critical_count": critical_count,
                "warning_count": warning_count
            },
            "anomalies": anomalies[:10],
            "frequent_patterns": frequent_patterns,
            "parsed_logs": parsed_logs,
            "ai_summary": ai_summary,
            "refined_clusters": refined_clusters,
            "universal_format": {
                "enabled": True,
                "templates_detected": universal_summary['templates_detected'],
                "anomalies_found": universal_summary['anomalies_found'],
                "processing_time": universal_summary['processing_time']
            }
        }
        
        if hasattr(parser, 'unparsed_logs') and parser.unparsed_logs:
            result["unparsed_logs"] = {
                "count": len(parser.unparsed_logs),
                "percentage": round((len(parser.unparsed_logs) / (total_logs + len(parser.unparsed_logs))) * 100, 2),
                "sample": parser.unparsed_logs[:10],
                "analysis": parser.unparsed_analysis
            }
            print(f"[WARNING] {len(parser.unparsed_logs)} unparsed logs included in response")
        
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
        parser = analysis_store.get('_parser')
        if not parser:
            raise HTTPException(
                status_code=400, 
                detail="No logs have been uploaded yet. Please upload logs first."
            )
        
        print("\n[AI ANALYSIS] Starting on-demand Gemini analysis...")
        
        insights_result = parser.generate_and_store_insights()
        
        print(f"[AI ANALYSIS] Complete! Generated {insights_result['insights_generated']} insights")
        
        chroma_service = get_chroma_service()
        all_cluster_ids = chroma_service.get_all_cluster_ids()
        
        ai_insights = []
        for cluster_id in all_cluster_ids:
            insight = chroma_service.get_cluster_insight(cluster_id)
            if insight:
                ai_insights.append(insight)
        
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
    2. If found and analyzed ? return it
    3. If not analyzed or not found ? generate with Gemini ? store ? return
    
    This provides on-demand, lazy AI analysis per cluster.
    """
    try:
        chroma_service = get_chroma_service()
        
        existing_insight = chroma_service.get_cluster_insight(cluster_id)
        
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
        
        print(f"[CACHE MISS] Generating new AI insight for cluster {cluster_id}")
        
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
        
        from src.llm_analyzer import LLMLogAnalyzer
        llm_analyzer = LLMLogAnalyzer()
        
        template = cluster.get_template()
        sample_logs = parser.log_lines_by_cluster.get(int(cluster_id), [])[:5]
        
        print(f"[GEMINI] Analyzing cluster {cluster_id}: {template[:60]}...")
        
        insight_data = llm_analyzer.generate_cluster_insight(
            template, sample_logs, cluster_id
        )
        
        total_logs_parsed = sum(c.size for c in parser.template_miner.drain.clusters)
        total_logs = total_logs_parsed if total_logs_parsed > 0 else parser.total_lines
        
        chroma_service.store_cluster_insight(
            cluster_id=cluster_id,
            cluster_template=template,
            natural_language_explanation=insight_data['explanation'],
            suggested_fix=insight_data['fix'],
            log_samples=sample_logs,
            metadata={
                "cluster_size": cluster.size,
                "percentage": (cluster.size / total_logs * 100) if total_logs > 0 else 0,
                "ai_analyzed": True
            }
        )
        
        print(f"[SUCCESS] Generated and stored AI insight for cluster {cluster_id}")
        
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

@app.post("/api/process-log")
async def process_log(file: UploadFile = File(...)):
    """
    Universal log processing endpoint.
    Accepts a log file, detects format, parses, and returns structured JSON.
    """
    if not file.filename.endswith(('.log', '.txt', '.csv')):
        raise HTTPException(status_code=400, detail="Only .log, .txt, and .csv files are supported")
    
    try:
        content = await file.read()
        log_data = content.decode('utf-8', errors='ignore')
        
        processor = UniversalLogProcessor()
        structured_logs = processor.process(log_data)
        
        return JSONResponse(content={
            "success": True,
            "filename": file.filename,
            "total_logs": len(structured_logs),
            "structured_logs": structured_logs
        })
    
    except Exception as e:
        import traceback
        error_detail = f"Error processing log: {str(e)}\n{traceback.format_exc()}"
        print(error_detail)
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/process-universal")
async def process_universal_log(file: UploadFile = File(...)):
    """
    Universal log processor endpoint.
    Cleans, parses, and formats any log file into standardized JSON structure.
    
    Returns:
        - Cleaned and structured logs with timestamp, level, source, template, and message
        - Summary with total logs, templates detected, anomalies found, and processing time
    """
    try:
        content = await file.read()
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.log') as temp_file:
            temp_file.write(content)
            temp_path = temp_file.name
        
        try:
            processor = UniversalLogProcessor()
            result = processor.process_file(temp_path, file_type='auto')
            
            return JSONResponse(content=result)
            
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)
                
    except Exception as e:
        import traceback
        error_detail = f"Error processing log file: {str(e)}\n{traceback.format_exc()}"
        print(error_detail)
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/rca")
async def perform_rca_analysis(request: RCARequest):
    """
    Root Cause Analysis endpoint with caching.
    
    Pipeline:
    1. Check if RCA exists in cache (ChromaDB) for this cluster_id
    2. If cached, return immediately (fast retrieval)
    3. If not cached, compute anomaly score using Isolation Forest
    4. Retrieve similar past incidents from ChromaDB
    5. Generate RCA summary using Gemini (RAG)
    6. Store result in incident memory for future fast retrieval
    
    Returns:
        Complete RCA analysis with root cause, confidence, and recommendations
    """
    try:
        print(f"\n[RCA] Request for cluster {request.cluster_id}")
        
        chroma_service = get_chroma_service()
        rca_engine = create_rca_engine(chroma_service)
        
        try:
            cached_result = rca_engine.get_cached_rca(request.cluster_id)
            if cached_result:
                print(f"[RCA] Cache hit! Returning stored result for cluster {request.cluster_id}")
                return JSONResponse(content={
                    "success": True,
                    "cluster_id": request.cluster_id,
                    "rca": cached_result,
                    "cached": True
                })
        except Exception as cache_error:
            print(f"   Cache check failed: {cache_error}, proceeding with analysis...")
        
        print(f"   Running full analysis...")
        rca_result = rca_engine.analyze_anomaly(
            template=request.template,
            log_samples=request.log_samples,
            cluster_size=request.cluster_size,
            frequency=request.frequency,
            time_delta=request.time_delta,
            message_length=request.message_length,
            error_density=request.error_density
        )
        
        rca_result['cluster_id'] = request.cluster_id
        
        print(f"[RCA] Analysis complete for cluster {request.cluster_id}")
        print(f"   Root Cause: {rca_result.get('root_cause', 'N/A')[:80]}...")
        print(f"   Confidence: {rca_result.get('confidence_score', 0):.2f}")
        
        return JSONResponse(content={
            "success": True,
            "cluster_id": request.cluster_id,
            "rca": rca_result,
            "cached": False
        })
        
    except Exception as e:
        import traceback
        error_detail = f"Error performing RCA: {str(e)}\n{traceback.format_exc()}"
        print(error_detail)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/rca/history")
async def get_rca_history(limit: int = 10):
    """
    Get RCA history from incident memory.
    Returns the most recent RCA analyses.
    """
    try:
        chroma_service = get_chroma_service()
        rca_engine = create_rca_engine(chroma_service)
        
        if not rca_engine.incident_collection:
            return JSONResponse(content={
                "success": True,
                "history": [],
                "message": "No incident memory available"
            })
        
        results = rca_engine.incident_collection.get(
            limit=limit,
            include=["metadatas", "documents"]
        )
        
        history = []
        if results and results['ids']:
            for i, incident_id in enumerate(results['ids']):
                metadata = results['metadatas'][i] if results['metadatas'] else {}
                history.append({
                    "id": incident_id,
                    "template": metadata.get("template", ""),
                    "root_cause": metadata.get("root_cause", ""),
                    "confidence_score": metadata.get("confidence_score", 0.0),
                    "severity": metadata.get("severity", "UNKNOWN"),
                    "timestamp": metadata.get("timestamp", "")
                })
        
        return JSONResponse(content={
            "success": True,
            "history": history,
            "total": len(history)
        })
        
    except Exception as e:
        import traceback
        error_detail = f"Error fetching RCA history: {str(e)}\n{traceback.format_exc()}"
        print(error_detail)
        raise HTTPException(status_code=500, detail=str(e))


if DIST_DIR.exists():
    app.mount("/", StaticFiles(directory=DIST_DIR, html=True), name="frontend")


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "8000"))
    print("Starting LogSage API server...")
    if not GEMINI_API_KEY:
        print("Note: GEMINI_API_KEY is not set — AI insights and RCA are disabled.")
    uvicorn.run("api:app", host="0.0.0.0", port=port, reload=os.getenv("RELOAD", "0") == "1")
