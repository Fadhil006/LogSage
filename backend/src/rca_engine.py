"""
Root Cause Analysis (RCA) Engine
Combines Isolation Forest, ChromaDB vector search, and Gemini RAG for intelligent RCA
"""

import numpy as np
from typing import Dict, List, Optional, Tuple
import json
from datetime import datetime
from uuid import uuid4
import re
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import google.generativeai as genai

try:
    from .config import GEMINI_API_KEY, LLM_MODEL
except ImportError:
    from config import GEMINI_API_KEY, LLM_MODEL


class RCAEngine:
    """Root Cause Analysis engine with anomaly scoring and RAG-based diagnosis"""
    
    def __init__(self, chroma_service=None):
        """
        Initialize RCA Engine
        
        Args:
            chroma_service: ChromaDB service instance for vector retrieval
        """
        self.chroma_service = chroma_service
        self.isolation_forest = None
        self.scaler = StandardScaler()
        
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel(LLM_MODEL)
        
        if self.chroma_service and self.chroma_service.client:
            try:
                self.incident_collection = self.chroma_service.client.get_or_create_collection(
                    name="incident_memory",
                    metadata={"description": "Historical RCA results for incident learning"}
                )
                print("RCA incident memory collection initialized")
            except Exception as e:
                print(f"Could not initialize incident collection: {e}")
                self.incident_collection = None
        else:
            self.incident_collection = None
    
    def compute_anomaly_score(
        self,
        frequency: float,
        cluster_size: int,
        time_delta: Optional[float] = None,
        message_length: Optional[int] = None,
        error_density: float = 0.0
    ) -> Tuple[float, str]:
        """
        Compute anomaly score using Isolation Forest
        
        Args:
            frequency: Pattern frequency (0-1)
            cluster_size: Number of logs in cluster
            time_delta: Time since last occurrence (seconds, optional)
            message_length: Length of log message (optional)
            error_density: Ratio of errors in surrounding logs (0-1)
        
        Returns:
            (score, severity): Anomaly score (0-1) and severity level
        """
        features = [
            frequency * 100,  # Scale to 0-100
            cluster_size,
            time_delta if time_delta is not None else 0,
            message_length if message_length is not None else 100,
            error_density * 100
        ]
        
        if self.isolation_forest is None:
            self.isolation_forest = IsolationForest(
                contamination=0.05,
                random_state=42,
                n_estimators=100
            )
            self.isolation_forest.fit([features])
        
        raw_score = -self.isolation_forest.decision_function([features])[0]
        
        normalized_score = min(max((raw_score + 0.5) / 1.0, 0), 1)
        
        if normalized_score > 0.85:
            severity = "CRITICAL"
        elif normalized_score > 0.65:
            severity = "HIGH"
        elif normalized_score > 0.45:
            severity = "MEDIUM"
        else:
            severity = "LOW"
        
        return round(normalized_score, 3), severity
    
    def extract_code_locations(
        self,
        log_samples: List[str]
    ) -> List[Dict]:
        """
        Extract code locations (file, line, function) from log messages
        
        Args:
            log_samples: List of log messages
        
        Returns:
            List of extracted code locations with patterns
        """
        locations = []
        
        patterns = [
            r'at\s+([a-zA-Z0-9_.]+)\(([^:]+):(\d+)\)',
            r'File\s+"([^"]+)",\s+line\s+(\d+)(?:,\s+in\s+(\w+))?',
            r'at\s+([^\s]+)\s+in\s+([^:]+):line\s+(\d+)',
            r'(?:in|at|from)\s+([a-zA-Z0-9_./\\-]+\.(?:py|java|js|ts|cpp|cs|rb)):(\d+)',
            r'(?:in|at|from)\s+([a-zA-Z0-9_]+)\(\)',
            r'(?:in|at|from)\s+([A-Z][a-zA-Z0-9_]*(?:\.[A-Z][a-zA-Z0-9_]*)*)',
        ]
        
        for log in log_samples:
            for pattern in patterns:
                matches = re.finditer(pattern, log)
                for match in matches:
                    groups = match.groups()
                    
                    if len(groups) >= 2 and groups[1].isdigit():
                        locations.append({
                            "type": "file_line",
                            "file": groups[0],
                            "line": int(groups[1]),
                            "function": groups[2] if len(groups) > 2 else None,
                            "raw_text": match.group(0)
                        })
                    elif len(groups) >= 1:
                        locations.append({
                            "type": "symbol",
                            "symbol": groups[0],
                            "raw_text": match.group(0)
                        })
        
        return locations
    
    def analyze_code_locations(
        self,
        locations: List[Dict],
        log_template: str
    ) -> Optional[Dict]:
        """
        Analyze extracted code locations to find most likely error source
        
        Args:
            locations: Extracted code locations
            log_template: Log template pattern
        
        Returns:
            Primary code location with analysis
        """
        if not locations:
            return None
        
        location_counts = {}
        for loc in locations:
            if loc["type"] == "file_line":
                key = f"{loc['file']}:{loc['line']}"
                if key not in location_counts:
                    location_counts[key] = {
                        "file": loc["file"],
                        "line": loc["line"],
                        "function": loc.get("function"),
                        "count": 0,
                        "type": "file_line"
                    }
                location_counts[key]["count"] += 1
            else:
                key = loc["symbol"]
                if key not in location_counts:
                    location_counts[key] = {
                        "symbol": loc["symbol"],
                        "count": 0,
                        "type": "symbol"
                    }
                location_counts[key]["count"] += 1
        
        if location_counts:
            most_common = max(location_counts.values(), key=lambda x: x["count"])
            most_common["confidence"] = min(most_common["count"] / len(locations), 1.0)
            return most_common
        
        return None
    
    def retrieve_similar_incidents(
        self,
        log_template: str,
        n_results: int = 3
    ) -> List[Dict]:
        """
        Retrieve similar past incidents using vector search
        
        Args:
            log_template: Current anomaly template
            n_results: Number of similar incidents to retrieve
        
        Returns:
            List of similar incidents with metadata
        """
        if not self.incident_collection:
            print("Incident collection not available, skipping similarity search")
            return []
        
        try:
            results = self.incident_collection.query(
                query_texts=[log_template],
                n_results=n_results
            )
            
            similar_incidents = []
            if results and results['ids'] and len(results['ids']) > 0:
                for i, incident_id in enumerate(results['ids'][0]):
                    metadata = results['metadatas'][0][i] if results['metadatas'] else {}
                    similar_incidents.append({
                        "id": incident_id,
                        "template": metadata.get("template", ""),
                        "root_cause": metadata.get("root_cause", ""),
                        "confidence_score": metadata.get("confidence_score", 0.0),
                        "timestamp": metadata.get("timestamp", "")
                    })
            
            print(f"Retrieved {len(similar_incidents)} similar incidents")
            return similar_incidents
            
        except Exception as e:
            print(f"Error retrieving similar incidents: {e}")
            return []
    
    def generate_rca_summary(
        self,
        current_log: str,
        log_samples: List[str],
        anomaly_score: float,
        severity: str,
        retrieved_incidents: List[Dict],
        cluster_size: int,
        frequency: float,
        code_location: Optional[Dict] = None
    ) -> Dict:
        """
        Generate RCA summary using Gemini with RAG context
        
        Args:
            current_log: Current anomaly template
            log_samples: Sample logs from the cluster
            anomaly_score: Computed anomaly score
            severity: Severity level
            retrieved_incidents: Similar past incidents
            cluster_size: Size of the cluster
            frequency: Frequency of the pattern
            code_location: Extracted code location (optional)
        
        Returns:
            RCA summary with root cause, confidence, and explanation
        """
        context = ""
        if retrieved_incidents:
            context = "### Similar Past Incidents:\n"
            for i, incident in enumerate(retrieved_incidents, 1):
                context += f"\n**Incident {i}:**\n"
                context += f"- Template: {incident['template']}\n"
                context += f"- Root Cause: {incident['root_cause']}\n"
                context += f"- Confidence: {incident['confidence_score']}\n"
        else:
            context = "No similar past incidents found in memory."
        
        samples_text = "\n".join([f"- {sample}" for sample in log_samples[:5]])
        
        code_location_text = ""
        if code_location:
            if code_location["type"] == "file_line":
                code_location_text = f"""

**File:** {code_location.get('file', 'Unknown')}
**Line:** {code_location.get('line', 'Unknown')}
**Function:** {code_location.get('function', 'Unknown')}
**Detection Confidence:** {code_location.get('confidence', 0)*100:.0f}%

This location appears in {code_location.get('confidence', 0)*100:.0f}% of the log samples, suggesting it's the primary error source."""
            else:
                code_location_text = f"""

**Symbol:** {code_location.get('symbol', 'Unknown')}
**Detection Confidence:** {code_location.get('confidence', 0)*100:.0f}%

This symbol appears frequently in error logs."""
        
        prompt = f"""You are an expert AI system performing Root Cause Analysis (RCA) on system logs.

{context}

**Template:** {current_log}

**Sample Logs:**
{samples_text}

**Statistics:**
- Anomaly Score: {anomaly_score} (0=normal, 1=severe anomaly)
- Severity: {severity}
- Cluster Size: {cluster_size} occurrences
- Frequency: {frequency*100:.2f}% of total logs
{code_location_text}

Analyze this anomaly and provide a root cause diagnosis. Consider:
1. The pattern's rarity and severity
2. Similar past incidents (if any)
3. Error patterns, failure modes, or system behavior
4. Potential impact on system operation
5. Code location information (if provided above)

Respond **strictly** in valid JSON format:
{{
  "root_cause": "Brief 1-2 sentence diagnosis of the underlying issue",
  "confidence_score": 0.0-1.0,
  "explanation": "Detailed explanation (2-3 sentences) of why this is happening and its implications",
  "related_incidents": ["id1", "id2"],
  "recommended_action": "Immediate action to take",
  "technical_details": "Technical context or system component involved",
  "code_location": {{"file": "path/to/file", "line": 123, "function": "functionName", "description": "Why this location is likely the cause"}}
}}

If code location was provided in the input, include it in your response with additional context about why that location is causing the issue.
Ensure the JSON is valid and parseable."""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=0.3,  # Lower temperature for more factual analysis
                    candidate_count=1
                )
            )
            
            response_text = response.text.strip()
            
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.startswith("```"):
                response_text = response_text[3:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            response_text = response_text.strip()
            
            rca_result = json.loads(response_text)
            
            required_fields = ["root_cause", "confidence_score", "explanation"]
            for field in required_fields:
                if field not in rca_result:
                    rca_result[field] = "N/A" if field != "confidence_score" else 0.5
            
            rca_result["confidence_score"] = float(rca_result["confidence_score"])
            
            rca_result["anomaly_score"] = anomaly_score
            rca_result["severity"] = severity
            rca_result["timestamp"] = datetime.now().isoformat()
            
            print(f"RCA generated successfully (confidence: {rca_result['confidence_score']:.2f})")
            return rca_result
            
        except json.JSONDecodeError as e:
            print(f"Failed to parse LLM response as JSON: {e}")
            print(f"Raw response: {response_text[:500]}")
            return {
                "root_cause": "Failed to generate structured RCA",
                "confidence_score": 0.0,
                "explanation": f"LLM returned unparseable response: {response_text[:200]}",
                "related_incidents": [],
                "recommended_action": "Manual investigation required",
                "technical_details": "RCA engine error",
                "anomaly_score": anomaly_score,
                "severity": severity,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error generating RCA: {e}")
            return {
                "root_cause": "Error during RCA generation",
                "confidence_score": 0.0,
                "explanation": str(e),
                "related_incidents": [],
                "recommended_action": "Check system logs and retry",
                "technical_details": "RCA engine exception",
                "anomaly_score": anomaly_score,
                "severity": severity,
                "timestamp": datetime.now().isoformat()
            }
    
    def store_rca_result(
        self,
        template: str,
        rca: Dict,
        embedding_text: Optional[str] = None
    ) -> bool:
        """
        Store RCA result in incident memory for future retrieval with cluster_id for caching
        
        Args:
            template: Log template
            rca: RCA result dictionary (should contain cluster_id)
            embedding_text: Custom text for embedding (optional)
        
        Returns:
            True if stored successfully
        """
        if not self.incident_collection:
            print("Incident collection not available, skipping storage")
            return False
        
        try:
            cluster_id = rca.get("cluster_id")
            incident_id = f"incident_{cluster_id}" if cluster_id else f"incident_{uuid4().hex[:8]}"
            
            embed_text = embedding_text or f"{template}\n{rca.get('root_cause', '')}\n{rca.get('explanation', '')}"
            
            metadata = {
                "template": template,
                "root_cause": rca.get("root_cause", ""),
                "explanation": rca.get("explanation", "")[:1000],  # Limit size
                "confidence_score": float(rca.get("confidence_score", 0.0)),
                "severity": rca.get("severity", "UNKNOWN"),
                "timestamp": rca.get("timestamp", datetime.now().isoformat()),
                "recommended_action": rca.get("recommended_action", "")[:500],
                "anomaly_score": float(rca.get("anomaly_score", 0.0)),
            }
            
            if cluster_id:
                metadata["cluster_id"] = str(cluster_id)
            
            if rca.get("code_location"):
                code_loc = rca["code_location"]
                if code_loc.get("file"):
                    metadata["code_file"] = str(code_loc["file"])
                if code_loc.get("line"):
                    metadata["code_line"] = str(code_loc["line"])
                if code_loc.get("function"):
                    metadata["code_function"] = str(code_loc["function"])
            
            self.incident_collection.add(
                ids=[incident_id],
                documents=[embed_text],
                metadatas=[metadata]
            )
            
            print(f"Stored RCA result: {incident_id}" + (f" (cluster: {cluster_id})" if cluster_id else ""))
            return True
            
        except Exception as e:
            print(f"Error storing RCA result: {e}")
            return False
    
    def analyze_anomaly(
        self,
        template: str,
        log_samples: List[str],
        cluster_size: int,
        frequency: float,
        time_delta: Optional[float] = None,
        message_length: Optional[int] = None,
        error_density: float = 0.0
    ) -> Dict:
        """
        Complete RCA pipeline for an anomaly
        
        Args:
            template: Log template
            log_samples: Sample logs from cluster
            cluster_size: Size of the cluster
            frequency: Pattern frequency
            time_delta: Time since last occurrence
            message_length: Length of log message
            error_density: Error density in surrounding logs
        
        Returns:
            Complete RCA result
        """
        print(f"Starting RCA for anomaly: {template[:80]}...")
        
        anomaly_score, severity = self.compute_anomaly_score(
            frequency, cluster_size, time_delta, message_length, error_density
        )
        print(f"   Anomaly score: {anomaly_score} ({severity})")
        
        print(f"   Extracting code locations from logs...")
        extracted_locations = self.extract_code_locations(log_samples)
        primary_location = self.analyze_code_locations(extracted_locations, template)
        
        if primary_location:
            if primary_location["type"] == "file_line":
                print(f"   Code location found: {primary_location['file']}:{primary_location['line']} "
                      f"(confidence: {primary_location['confidence']*100:.0f}%)")
            else:
                print(f"   Code symbol found: {primary_location['symbol']} "
                      f"(confidence: {primary_location['confidence']*100:.0f}%)")
        else:
            print(f"   No code location patterns detected in logs")
        
        similar_incidents = self.retrieve_similar_incidents(template)
        print(f"    Found {len(similar_incidents)} similar incidents")
        
        rca_result = self.generate_rca_summary(
            template,
            log_samples,
            anomaly_score,
            severity,
            similar_incidents,
            cluster_size,
            frequency,
            code_location=primary_location
        )
        
        self.store_rca_result(template, rca_result)
        
        print(f"RCA complete for anomaly")
        return rca_result
    
    def get_cached_rca(self, cluster_id: str) -> Optional[Dict]:
        """
        Retrieve cached RCA result from ChromaDB by cluster_id
        
        Args:
            cluster_id: The cluster ID to lookup
            
        Returns:
            Cached RCA result if found, None otherwise
        """
        if not self.chroma_service:
            return None
        
        try:
            results = self.chroma_service.query_collection(
                collection_name="incident_memory",
                query_texts=[f"cluster_{cluster_id}"],
                n_results=1,
                where={"cluster_id": cluster_id}
            )
            
            if results and results.get('metadatas') and len(results['metadatas']) > 0:
                metadata = results['metadatas'][0][0]
                print(f"   Found cached RCA for cluster {cluster_id}")
                return metadata
            
            return None
            
        except Exception as e:
            print(f"   Error retrieving cached RCA: {e}")
            return None


def create_rca_engine(chroma_service=None):
    """Factory function to create RCA engine instance"""
    return RCAEngine(chroma_service)
