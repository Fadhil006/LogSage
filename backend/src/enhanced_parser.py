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
    def __init__(self, use_llm=True, enable_cleaning=False):
        config = TemplateMinerConfig()
        config.profiling_enabled = False
        config.drain_sim_th = 0.5
        config.drain_depth = 4
        config.drain_max_children = 100
        
        from pathlib import Path
        project_root = Path(__file__).parent.parent.parent
        state_file = project_root / "other" / "drain3_state.bin"
        persistence = FilePersistence(str(state_file))
        self.template_miner = TemplateMiner(persistence, config)
        
        self.use_llm = use_llm
        if use_llm:
            self.llm_analyzer = LLMLogAnalyzer()
            self.chroma_service = get_chroma_service()
        
        # Initialize data cleaner (disabled by default to preserve original log format)
        self.enable_cleaning = enable_cleaning
        if enable_cleaning:
            self.data_cleaner = LogDataCleaner()
        
        self.total_lines = 0
        self.new_patterns = []
        self.changed_patterns = []
        self.log_lines_by_cluster = {}
        self.cleaning_stats = None
    
    def parse_logs(self, log_file):
        print("=== Starting Log Parsing with Drain3 ===\n")
        
        # Data cleaning step (optional but recommended)
        if self.enable_cleaning:
            print("[CLEANING] Starting data cleaning...")
            import tempfile
            temp_cleaned = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log')
            temp_cleaned.close()
            
            # Clean the data
            _, self.cleaning_stats = self.data_cleaner.clean_log_file(
                log_file,
                output_path=temp_cleaned.name
            )
            
            # Use cleaned file for parsing
            log_file = temp_cleaned.name
            print(f"[CLEANING] Complete! {self.cleaning_stats['cleaned_lines']} lines ready for parsing\n")
        
        with open(log_file, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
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
        
        print(f"[COMPLETE] Parsed {self.total_lines} log lines\n")
    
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
        
        # Always get chroma service for storage
        chroma_service = get_chroma_service()
        
        print("\n" + "=" * 80)
        print("STORING CLUSTER METADATA IN CHROMADB (WITHOUT AI INSIGHTS)")
        print("=" * 80 + "\n")
        
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        clusters_stored = 0
        
        for cluster in clusters_sorted:
            cluster_id = str(cluster.cluster_id)
            template = cluster.get_template()
            sample_logs = self.log_lines_by_cluster.get(int(cluster_id), [])[:5]
            
            # Store basic cluster info WITHOUT generating Gemini insights
            # This is fast and just stores the raw data
            try:
                success = chroma_service.store_cluster_insight(
                    cluster_id=cluster_id,
                    cluster_template=template,
                    natural_language_explanation="[Not yet analyzed - Click AI Summarize button]",
                    suggested_fix="[Waiting for AI analysis]",
                    log_samples=sample_logs,
                    metadata={
                        "cluster_size": cluster.size,
                        "percentage": (cluster.size / self.total_lines * 100) if self.total_lines > 0 else 0,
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
        
        insights_generated = 0
        insights_skipped = 0
        
        for cluster in clusters_sorted:
            cluster_id = str(cluster.cluster_id)
            
            # Check if insight already analyzed
            existing = self.chroma_service.get_cluster_insight(cluster_id)
            if existing and existing.get("natural_language_explanation") != "[Not yet analyzed - Click AI Summarize button]":
                print(f"[SKIP] Cluster {cluster_id} already analyzed")
                insights_skipped += 1
                continue
            
            template = cluster.get_template()
            sample_logs = self.log_lines_by_cluster.get(int(cluster_id), [])[:5]
            
            print(f"[ANALYZING] Cluster {cluster_id} - {template[:60]}...")
            
            try:
                # Generate insight using Gemini
                insight = self.llm_analyzer.generate_cluster_insight(
                    template, sample_logs, cluster_id
                )
                
                # Update in ChromaDB with real AI insights
                success = self.chroma_service.store_cluster_insight(
                    cluster_id=cluster_id,
                    cluster_template=template,
                    natural_language_explanation=insight['explanation'],
                    suggested_fix=insight['fix'],
                    log_samples=sample_logs,
                    metadata={
                        "cluster_size": cluster.size,
                        "percentage": (cluster.size / self.total_lines * 100) if self.total_lines > 0 else 0,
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
    # Initialize parser
    parser = EnhancedLogParser(use_llm=True)
    
    # Optional: Pre-clustering analysis
    print("=" * 80)
    # This is for standalone testing only
    # When used via API, files are uploaded through the frontend
    print("=" * 80)
    print("NOTE: This parser is designed to be used via the FastAPI backend.")
    print("Upload log files through the web interface at http://localhost:5174")
    print("=" * 80)
    print("\nTo test standalone, provide a log file path as argument:")
    print("  python -m src.custom.enhanced_parser /path/to/your/logfile.txt")
    
    # Check if a file path was provided as command line argument
    if len(sys.argv) > 1:
        log_file_path = sys.argv[1]
        print(f"\nProcessing log file: {log_file_path}\n")
        
        # Parse logs with Drain3
        parser.parse_logs(log_file_path)
        
        # Analyze patterns
        parser.analyze_patterns()
        
        # Post-clustering enhancement
        if parser.use_llm:
            refined_clusters = parser.post_clustering_enhancement()
        
        # Export structured data
        from pathlib import Path
        project_root = Path(__file__).parent.parent.parent
        parser.export_structured_logs(str(project_root / "other" / "structured_logs.json"))
    else:
        print("\nNo log file provided. Exiting...")
