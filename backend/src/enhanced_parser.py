import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))

from drain3 import TemplateMiner
from drain3.file_persistence import FilePersistence
from drain3.template_miner_config import TemplateMinerConfig
from llm_analyzer import LLMLogAnalyzer
from chroma_service import get_chroma_service
from data_cleaner import LogDataCleaner
from config import RARE_PATTERN_THRESHOLD, FREQUENCY_THRESHOLD
import json

class EnhancedLogParser:
    def __init__(self, use_llm=True, enable_cleaning=True):
        config = TemplateMinerConfig()
        config.profiling_enabled = False
        config.drain_sim_th = 0.7
        config.drain_depth = 3
        config.drain_max_children = 50
        
        self.template_miner = TemplateMiner(config=config)
        
        self.use_llm = use_llm
        if use_llm:
            self.llm_analyzer = LLMLogAnalyzer()
            self.chroma_service = get_chroma_service()
        
        self.enable_cleaning = enable_cleaning
        if enable_cleaning:
            self.data_cleaner = LogDataCleaner()
        
        self.total_lines = 0
        self.new_patterns = []
        self.changed_patterns = []
        self.log_lines_by_cluster = {}
        self.cleaning_stats = None
        self.unparsed_logs = []
        self.unparsed_analysis = None
    
    def parse_logs(self, log_file):
        print("=== Starting Log Parsing with Drain3 ===\n")
        
        if self.enable_cleaning:
            print("[CLEANING] Starting data cleaning...")
            import tempfile
            temp_cleaned = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log')
            temp_cleaned.close()
            
            _, self.cleaning_stats = self.data_cleaner.clean_log_file(
                log_file,
                output_path=temp_cleaned.name
            )
            
            log_file = temp_cleaned.name
            print(f"[CLEANING] Complete! {self.cleaning_stats['cleaned_lines']} lines ready for parsing\n")
        
        with open(log_file, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                try:
                    result = self.template_miner.add_log_message(line)
                    self.total_lines += 1
                    cluster_id = result["cluster_id"]
                    
                    if cluster_id not in self.log_lines_by_cluster:
                        self.log_lines_by_cluster[cluster_id] = []
                    self.log_lines_by_cluster[cluster_id].append(line)
                    
                    if result["change_type"] == "cluster_created":
                        self.new_patterns.append({
                            "line": line,
                            "cluster_id": cluster_id,
                            "template": result["template_mined"]
                        })
                        if self.use_llm and len(self.new_patterns) <= 5:
                            print(f"[NEW PATTERN] {result['template_mined']}")
                            analysis = self.llm_analyzer.classify_new_pattern(line, result["template_mined"])
                            print(f"LLM Analysis:\n{analysis}\n")
                    
                    elif result["change_type"] == "cluster_template_changed":
                        self.changed_patterns.append({
                            "line": line,
                            "cluster_id": cluster_id,
                            "template": result["template_mined"]
                        })
                except Exception as e:
                    self.unparsed_logs.append(line)
                    print(f"[UNPARSED] Failed to parse log: {line[:60]}... (Error: {str(e)})")
        
        print(f"[COMPLETE] Parsed {self.total_lines} log lines\n")
        
        if self.unparsed_logs:
            print(f"[WARNING] {len(self.unparsed_logs)} logs could not be parsed by Drain3")
            self._analyze_unparsed_logs()
    
    def post_clustering_enhancement(self):
        if not self.use_llm:
            return {}
        
        print("\n" + "=" * 80)
        print("POST-CLUSTERING ENHANCEMENT")
        print("=" * 80 + "\n")
        
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        refined_clusters = {}
        
        for i, cluster in enumerate(clusters_sorted[:5], 1):
            cluster_id = cluster.cluster_id
            template = cluster.get_template()
            sample_logs = self.log_lines_by_cluster.get(cluster_id, [])[:5]
            
            print(f"Refining Cluster {cluster_id} (Count: {cluster.size})...")
            refinement = self.llm_analyzer.refine_cluster_template(
                template, sample_logs, cluster_id
            )
            print(f"{refinement}\n")
            
            refined_clusters[cluster_id] = {
                "original_template": template,
                "refinement": refinement,
                "count": cluster.size
            }
        
        print("=" * 80)
        print("SEMANTIC CLUSTER MERGING")
        print("=" * 80 + "\n")
        
        cluster_templates = [(c.cluster_id, c.get_template()) for c in clusters_sorted[:15]]
        merge_suggestions = self.llm_analyzer.merge_similar_clusters(cluster_templates)
        print(merge_suggestions)
        
        return refined_clusters
    
    def analyze_patterns(self):
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        total_count = sum(cluster.size for cluster in clusters_sorted)
        
        frequent_patterns = []
        rare_patterns = []
        
        for cluster in clusters_sorted:
            pattern_info = {
                "template": cluster.get_template(),
                "count": cluster.size,
                "percentage": (cluster.size / total_count * 100),
                "cluster_id": cluster.cluster_id
            }
            
            if cluster.size <= RARE_PATTERN_THRESHOLD or pattern_info["percentage"] < FREQUENCY_THRESHOLD * 100:
                rare_patterns.append(pattern_info)
            else:
                frequent_patterns.append(pattern_info)
        
        print("=" * 80)
        print("DRAIN3 CLUSTERING RESULTS")
        print("=" * 80)
        
        print(f"\nFrequent Patterns ({len(frequent_patterns)} patterns):\n")
        for pattern in frequent_patterns[:10]:
            print(f"  [C{pattern['cluster_id']:>3}] Count: {pattern['count']:>4} ({pattern['percentage']:>5.1f}%) | {pattern['template']}")
        
        print(f"\nRare Patterns ({len(rare_patterns)} patterns):\n")
        for pattern in rare_patterns[:10]:
            print(f"  [C{pattern['cluster_id']:>3}] Count: {pattern['count']:>4} ({pattern['percentage']:>5.1f}%) | {pattern['template']}")
        
        print(f"\nStatistics:")
        print(f"  Total log lines: {self.total_lines}")
        print(f"  Total patterns: {len(clusters_sorted)}")
        print(f"  New patterns: {len(self.new_patterns)}")
        print(f"  Changed patterns: {len(self.changed_patterns)}")
        
        if self.use_llm and rare_patterns:
            print("\n" + "=" * 80)
            print("LLM ANOMALY ANALYSIS")
            print("=" * 80 + "\n")
            
            llm_analysis = self.llm_analyzer.analyze_rare_patterns(rare_patterns, self.total_lines)
            print(llm_analysis)
            
            print("\n" + "=" * 80)
            print("ANOMALY EXPLANATIONS")
            print("=" * 80 + "\n")
            
            for pattern in rare_patterns[:3]:
                cluster_id = pattern['cluster_id']
                sample_log = self.log_lines_by_cluster.get(cluster_id, [""])[0]
                if sample_log:
                    print(f"Anomaly: {pattern['template']}")
                    explanation = self.llm_analyzer.explain_anomaly(
                        sample_log, pattern['template']
                    )
                    print(f"{explanation}\n")
        
        return {
            "frequent_patterns": frequent_patterns,
            "rare_patterns": rare_patterns,
            "total_lines": self.total_lines,
            "new_patterns": len(self.new_patterns)
        }
    
    def store_cluster_metadata(self):
        """
        Store only cluster metadata (templates, samples) in ChromaDB WITHOUT generating AI insights.
        This is fast and allows immediate dashboard display.
        AI insights will be generated on-demand when user clicks lightbulb icon.
        """
        
        chroma_service = get_chroma_service()
        
        print("\n" + "=" * 80)
        print("STORING CLUSTER METADATA IN CHROMADB (WITHOUT AI INSIGHTS)")
        print("=" * 80 + "\n")
        
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        total_logs_parsed = sum(cluster.size for cluster in clusters_sorted)
        total_logs = total_logs_parsed if total_logs_parsed > 0 else self.total_lines
        
        clusters_stored = 0
        
        for cluster in clusters_sorted:
            cluster_id = str(cluster.cluster_id)
            template = cluster.get_template()
            sample_logs = self.log_lines_by_cluster.get(int(cluster_id), [])[:5]
            
            try:
                success = chroma_service.store_cluster_insight(
                    cluster_id=cluster_id,
                    cluster_template=template,
                    natural_language_explanation="[Not yet analyzed - Click AI Summarize button]",
                    suggested_fix="[Waiting for AI analysis]",
                    log_samples=sample_logs,
                    metadata={
                        "cluster_size": cluster.size,
                        "percentage": (cluster.size / total_logs * 100) if total_logs > 0 else 0,
                        "ai_analyzed": False  # Mark as not yet analyzed
                    }
                )
                
                if success:
                    print(f"[STORED] Cluster {cluster_id} metadata saved")
                    clusters_stored += 1
                    
            except Exception as e:
                print(f"[ERROR] Exception storing Cluster {cluster_id}: {str(e)}")
        
        print(f"\n[COMPLETE] Stored {clusters_stored} cluster metadata entries (fast, without AI analysis)")
        
        return {
            "clusters_stored": clusters_stored,
            "total_clusters": len(clusters_sorted)
        }
    
    def generate_and_store_insights(self):
        """
        Generate AI insights for all clusters and UPDATE them in ChromaDB.
        This is called ON-DEMAND when user clicks "AI Summarize" button.
        Only processes clusters that haven't been analyzed yet.
        """
        
        if not self.use_llm:
            print("[INFO] LLM is disabled. Skipping AI insight generation.")
            return {"insights_generated": 0}
        
        print("\n" + "=" * 80)
        print("GENERATING AI INSIGHTS WITH GEMINI (ON-DEMAND)")
        print("=" * 80 + "\n")
        
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        total_logs_parsed = sum(cluster.size for cluster in clusters_sorted)
        total_logs = total_logs_parsed if total_logs_parsed > 0 else self.total_lines
        
        insights_generated = 0
        insights_skipped = 0
        
        for cluster in clusters_sorted:
            cluster_id = str(cluster.cluster_id)
            
            existing = self.chroma_service.get_cluster_insight(cluster_id)
            if existing and existing.get("natural_language_explanation") != "[Not yet analyzed - Click AI Summarize button]":
                print(f"[SKIP] Cluster {cluster_id} already analyzed")
                insights_skipped += 1
                continue
            
            template = cluster.get_template()
            sample_logs = self.log_lines_by_cluster.get(int(cluster_id), [])[:5]
            
            print(f"[ANALYZING] Cluster {cluster_id} - {template[:60]}...")
            
            try:
                insight = self.llm_analyzer.generate_cluster_insight(
                    template, sample_logs, cluster_id
                )
                
                success = self.chroma_service.store_cluster_insight(
                    cluster_id=cluster_id,
                    cluster_template=template,
                    natural_language_explanation=insight['explanation'],
                    suggested_fix=insight['fix'],
                    log_samples=sample_logs,
                    metadata={
                        "cluster_size": cluster.size,
                        "percentage": (cluster.size / total_logs * 100) if total_logs > 0 else 0,
                        "ai_analyzed": True
                    }
                )
                
                if success:
                    print(f"[SUCCESS] AI insight generated for Cluster {cluster_id}")
                    insights_generated += 1
                else:
                    print(f"[ERROR] Failed to store insight for Cluster {cluster_id}")
                    
            except Exception as e:
                print(f"[ERROR] Exception processing Cluster {cluster_id}: {str(e)}")
        
        print(f"\n[COMPLETE] Generated {insights_generated} new AI insights, skipped {insights_skipped} already analyzed")
        
        return {
            "insights_generated": insights_generated,
            "insights_skipped": insights_skipped,
            "total_clusters": len(clusters_sorted)
        }
    
    def _analyze_unparsed_logs(self):
        """Analyze unparsed logs using Gemini API as fallback"""
        
        if not self.use_llm or not self.unparsed_logs:
            return
        
        unparsed_count = len(self.unparsed_logs)
        unparsed_percentage = (unparsed_count / (self.total_lines + unparsed_count)) * 100 if (self.total_lines + unparsed_count) > 0 else 0
        
        if unparsed_percentage < 5:
            print(f"[INFO] Only {unparsed_percentage:.1f}% logs unparsed - skipping fallback analysis")
            return
        
        print(f"\n[FALLBACK] Analyzing {unparsed_count} unparsed logs with Gemini...")
        
        sample_size = min(50, len(self.unparsed_logs))
        sample_logs = self.unparsed_logs[:sample_size]
        
        try:
            import google.generativeai as genai
            from src.config import GEMINI_API_KEY
            
            genai.configure(api_key=GEMINI_API_KEY)
            model = genai.GenerativeModel('gemini-2.0-flash-exp')
            
            prompt = f"""Analyze these {unparsed_count} log entries that could not be parsed by Drain3 clustering algorithm.

Sample of unparsed logs:
{chr(10).join(sample_logs[:20])}

Tasks:
1. Identify the log format/structure (JSON, syslog, custom, unstructured, etc.)
2. Detect common patterns or templates in these logs
3. Identify any anomalies or critical issues
4. Suggest how to handle these logs (custom parser, preprocessing, etc.)
5. Rate the severity: LOW (informational), MEDIUM (needs attention), HIGH (critical/errors)

Provide response in JSON format:
{{
    "format_detected": "...",
    "common_patterns": ["pattern1", "pattern2"],
    "anomalies": ["issue1", "issue2"],
    "handling_recommendation": "...",
    "severity": "LOW/MEDIUM/HIGH",
    "summary": "brief explanation"
}}"""

            response = model.generate_content(prompt)
            
            import json
            response_text = response.text.strip()
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            
            self.unparsed_analysis = json.loads(response_text.strip())
            
            print(f"[GEMINI ANALYSIS] Format: {self.unparsed_analysis.get('format_detected', 'Unknown')}")
            print(f"[GEMINI ANALYSIS] Severity: {self.unparsed_analysis.get('severity', 'UNKNOWN')}")
            print(f"[GEMINI ANALYSIS] Summary: {self.unparsed_analysis.get('summary', 'No summary')}")
            
            if self.unparsed_analysis.get('anomalies'):
                print(f"[GEMINI ANALYSIS] Anomalies detected: {', '.join(self.unparsed_analysis['anomalies'][:3])}")
            
        except Exception as e:
            print(f"[ERROR] Failed to analyze unparsed logs with Gemini: {str(e)}")
            self.unparsed_analysis = {
                "error": str(e),
                "severity": "UNKNOWN"
            }
    
    def export_structured_logs(self, output_file="structured_logs.json"):
        """Export structured log data for further analysis"""
        
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        structured_data = {
            "total_lines": self.total_lines,
            "total_patterns": len(clusters_sorted),
            "templates": [
                {
                    "template": cluster.get_template(),
                    "count": cluster.size,
                    "cluster_id": cluster.cluster_id,
                    "example_logs": self.log_lines_by_cluster.get(cluster.cluster_id, [])[:3]
                }
                for cluster in clusters_sorted
            ],
            "new_patterns": self.new_patterns,
            "changed_patterns": self.changed_patterns
        }
        
        with open(output_file, "w") as f:
            json.dump(structured_data, f, indent=2)
        
        print(f"\n[EXPORT] Structured logs exported to {output_file}")


if __name__ == "__main__":
    parser = EnhancedLogParser(use_llm=True)
    
    print("=" * 80)
    print("=" * 80)
    print("NOTE: This parser is designed to be used via the FastAPI backend.")
    print("Upload log files through the web interface at http://localhost:5174")
    print("=" * 80)
    print("\nTo test standalone, provide a log file path as argument:")
    print("  python -m src.custom.enhanced_parser /path/to/your/logfile.txt")
    
    if len(sys.argv) > 1:
        log_file_path = sys.argv[1]
        print(f"\nProcessing log file: {log_file_path}\n")
        
        parser.parse_logs(log_file_path)
        
        parser.analyze_patterns()
        
        if parser.use_llm:
            refined_clusters = parser.post_clustering_enhancement()
        
        from pathlib import Path
        project_root = Path(__file__).parent.parent.parent
        parser.export_structured_logs(str(project_root / "other" / "structured_logs.json"))
    else:
        print("\nNo log file provided. Exiting...")
