# DLT Log Parser - Adapted for Diagnostic Log and Trace Format

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))

from drain3 import TemplateMiner
from drain3.file_persistence import FilePersistence
from drain3.template_miner_config import TemplateMinerConfig
from llm_analyzer import LLMLogAnalyzer
from chroma_service import get_chroma_service
from data_cleaner import DLTDataCleaner
from config import RARE_PATTERN_THRESHOLD, FREQUENCY_THRESHOLD
import json
import csv

class DLTLogParser:
    """
    Parser for DLT (Diagnostic Log and Trace) format logs
    
    DLT Format:
    - Timestamp (Date and Time)
    - Index (Log ID)
    - ECU (Name)
    - Application ID
    - Log Message
    """
    
    def __init__(self, use_llm=True, enable_cleaning=False):
        # Configure Drain3
        config = TemplateMinerConfig()
        config.profiling_enabled = False
        config.drain_sim_th = 0.5
        config.drain_depth = 4
        config.drain_max_children = 100
        
        # Set path for drain3 state file
        project_root = Path(__file__).parent.parent.parent
        state_file = project_root / "other" / "dlt_drain3_state.bin"
        persistence = FilePersistence(str(state_file))
        self.template_miner = TemplateMiner(persistence, config)
        
        # Initialize LLM analyzer
        self.use_llm = use_llm
        if use_llm:
            self.llm_analyzer = LLMLogAnalyzer()
            self.chroma_service = get_chroma_service()
        
        # Initialize data cleaner (disabled by default for DLT to preserve format)
        self.enable_cleaning = enable_cleaning
        if enable_cleaning:
            self.data_cleaner = DLTDataCleaner()
        
        # Track metrics
        self.total_lines = 0
        self.log_lines_by_cluster = {}
        self.dlt_metadata = {}  # Store DLT-specific metadata
        self.cleaning_stats = None
        
    def parse_dlt_logs(self, csv_file):
        """Parse DLT format logs from CSV"""
        
        print("=== Starting DLT Log Parsing ===\n")
        
        # Data cleaning step (optional but recommended)
        if self.enable_cleaning:
            print("[CLEANING] Starting data cleaning...")
            # Create a temp cleaned file
            import tempfile
            temp_cleaned = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log')
            temp_cleaned.close()
            
            # Detect delimiter first for cleaning
            delimiter = self._detect_delimiter(csv_file)
            
            # Clean the data
            _, self.cleaning_stats = self.data_cleaner.clean_dlt_file(
                csv_file, 
                delimiter=delimiter, 
                output_path=temp_cleaned.name
            )
            
            # Use cleaned file for parsing
            csv_file = temp_cleaned.name
            print(f"[CLEANING] Complete! {self.cleaning_stats['cleaned_lines']} lines ready for parsing\n")
        
        # Check file content first
        with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
            first_line = f.readline().strip()
            print(f"[DEBUG] First line: {first_line[:100]}")
            
            # Check if it's a valid CSV with headers
            if ',' in first_line or '\t' in first_line:
                delimiter = ',' if ',' in first_line else '\t'
                print(f"[DEBUG] Detected delimiter: {'comma' if delimiter == ',' else 'tab'}")
            else:
                print(f"[WARNING] No CSV/TSV structure detected. File might be plain text.")
                print(f"[INFO] If this is a standard text log, it should use the Enhanced Parser instead.")
                print(f"[INFO] Trying to parse as plain text DLT format...")
        
        try:
            # Detect delimiter from first line
            with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
                first_line = f.readline().strip()
                
                # Check for custom delimiters
                if '||' in first_line:
                    print("[INFO] Detected '||' delimiter - using custom parsing")
                    self._parse_custom_delimiter(csv_file, '||')
                    return
                
            with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
                # Try to detect delimiter
                reader = csv.DictReader(f)
                row_count = 0
                
                for row in reader:
                    row_count += 1
                    # Extract DLT fields (try multiple column name variations)
                    timestamp = row.get('Timestamp', row.get('timestamp', row.get('Time', '')))
                    index = row.get('Index', row.get('index', row.get('ID', '')))
                    ecu = row.get('ECU', row.get('ecu', row.get('Ecu', '')))
                    app_id = row.get('Application ID', row.get('application_id', row.get('APID', '')))
                    message = row.get('Log Message', row.get('message', row.get('Message', row.get('Payload', ''))))
                    
                    if not message:
                        # If no message column found, might not be DLT format
                        if row_count == 1:
                            print(f"[WARNING] No message column found. Available columns: {list(row.keys())}")
                        continue
                    
                    # Process only the log message with Drain3
                    result = self.template_miner.add_log_message(message)
                    self.total_lines += 1
                    
                    cluster_id = result["cluster_id"]
                    
                    # Store full log entry with metadata
                    if cluster_id not in self.log_lines_by_cluster:
                        self.log_lines_by_cluster[cluster_id] = []
                        self.dlt_metadata[cluster_id] = {
                            'ecus': set(),
                            'app_ids': set(),
                            'timestamps': []
                        }
                    
                    self.log_lines_by_cluster[cluster_id].append(message)
                    if ecu:
                        self.dlt_metadata[cluster_id]['ecus'].add(ecu)
                    if app_id:
                        self.dlt_metadata[cluster_id]['app_ids'].add(app_id)
                    if timestamp:
                        self.dlt_metadata[cluster_id]['timestamps'].append(timestamp)
        
        except Exception as e:
            print(f"[ERROR] Error parsing DLT CSV: {e}")
            print(f"[INFO] Trying alternative TSV parsing...")
            # Fallback: try tab-separated
            self._parse_tsv(csv_file)
        
        print(f"[COMPLETE] Parsed {self.total_lines} DLT log lines\n")
    
    def _detect_delimiter(self, file_path):
        """Detect delimiter used in DLT file"""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            first_line = f.readline().strip()
            
            if '||' in first_line:
                return '||'
            elif '\t' in first_line:
                return '\t'
            elif ',' in first_line:
                return ','
            else:
                return ' '  # Default to space
    
    def _parse_custom_delimiter(self, file_path, delimiter):
        """Parse DLT logs with custom delimiter (e.g., '||')"""
        print(f"[INFO] Parsing DLT logs with custom delimiter: '{delimiter}'")
        
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                if not line.strip():
                    continue
                
                parts = [p.strip() for p in line.strip().split(delimiter)]
                
                if len(parts) >= 5:
                    # Expected format: Timestamp||Index||ECU||AppID||Message
                    timestamp = parts[0]
                    index = parts[1]
                    ecu = parts[2]
                    app_id = parts[3]
                    message = delimiter.join(parts[4:])  # Join remaining parts as message
                    
                    if not message:
                        continue
                    
                    # Process only the log message with Drain3
                    result = self.template_miner.add_log_message(message)
                    self.total_lines += 1
                    
                    cluster_id = result["cluster_id"]
                    
                    # Store full log entry with metadata
                    if cluster_id not in self.log_lines_by_cluster:
                        self.log_lines_by_cluster[cluster_id] = []
                        self.dlt_metadata[cluster_id] = {
                            'ecus': set(),
                            'app_ids': set(),
                            'timestamps': []
                        }
                    
                    self.log_lines_by_cluster[cluster_id].append(message)
                    if ecu:
                        self.dlt_metadata[cluster_id]['ecus'].add(ecu)
                    if app_id:
                        self.dlt_metadata[cluster_id]['app_ids'].add(app_id)
                    if timestamp:
                        self.dlt_metadata[cluster_id]['timestamps'].append(timestamp)
                else:
                    # If line doesn't have enough parts, parse entire line as message
                    print(f"[WARNING] Line {line_num} has fewer than 5 parts, parsing as plain text")
                    result = self.template_miner.add_log_message(line.strip())
                    self.total_lines += 1
                    cluster_id = result["cluster_id"]
                    
                    if cluster_id not in self.log_lines_by_cluster:
                        self.log_lines_by_cluster[cluster_id] = []
                    self.log_lines_by_cluster[cluster_id].append(line.strip())
    
    def _parse_tsv(self, file_path):
        """Fallback parser for tab/space separated DLT logs"""
        print("[INFO] Using TSV/space-separated parsing for DLT logs")
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                if not line.strip():
                    continue
                
                # Try tab-separated first
                parts = line.strip().split('\t')
                
                # If not enough tabs, try space-separated
                if len(parts) < 5:
                    parts = line.strip().split()
                
                if len(parts) >= 5:
                    # Expected DLT format: Timestamp, Index, ECU, AppID, Message
                    timestamp = parts[0]
                    index = parts[1] if len(parts) > 1 else ""
                    ecu = parts[2] if len(parts) > 2 else ""
                    app_id = parts[3] if len(parts) > 3 else ""
                    message = ' '.join(parts[4:])  # Join remaining parts as message
                    
                    result = self.template_miner.add_log_message(message)
                    self.total_lines += 1
                    cluster_id = result["cluster_id"]
                    
                    if cluster_id not in self.log_lines_by_cluster:
                        self.log_lines_by_cluster[cluster_id] = []
                        self.dlt_metadata[cluster_id] = {
                            'ecus': set(),
                            'app_ids': set(),
                            'timestamps': []
                        }
                    
                    self.log_lines_by_cluster[cluster_id].append(message)
                    if ecu:
                        self.dlt_metadata[cluster_id]['ecus'].add(ecu)
                    if app_id:
                        self.dlt_metadata[cluster_id]['app_ids'].add(app_id)
                    if timestamp:
                        self.dlt_metadata[cluster_id]['timestamps'].append(timestamp)
                elif line.strip():
                    # If line doesn't have DLT structure, parse as plain text
                    result = self.template_miner.add_log_message(line.strip())
                    self.total_lines += 1
                    cluster_id = result["cluster_id"]
                    
                    if cluster_id not in self.log_lines_by_cluster:
                        self.log_lines_by_cluster[cluster_id] = []
                    self.log_lines_by_cluster[cluster_id].append(line.strip())
    
    def analyze_patterns(self):
        """Analyze patterns with DLT metadata"""
        
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        total_count = sum(cluster.size for cluster in clusters_sorted)
        
        # Separate frequent vs rare patterns
        frequent_patterns = []
        rare_patterns = []
        
        for cluster in clusters_sorted:
            pattern_info = {
                "template": cluster.get_template(),
                "count": cluster.size,
                "percentage": (cluster.size / total_count * 100),
                "cluster_id": cluster.cluster_id,
                "ecus": list(self.dlt_metadata.get(cluster.cluster_id, {}).get('ecus', [])),
                "app_ids": list(self.dlt_metadata.get(cluster.cluster_id, {}).get('app_ids', []))
            }
            
            if cluster.size <= RARE_PATTERN_THRESHOLD or pattern_info["percentage"] < FREQUENCY_THRESHOLD * 100:
                rare_patterns.append(pattern_info)
            else:
                frequent_patterns.append(pattern_info)
        
        # Display results
        print("=" * 80)
        print("DLT LOG CLUSTERING RESULTS")
        print("=" * 80)
        
        print(f"\nFrequent Patterns ({len(frequent_patterns)} patterns):\n")
        for pattern in frequent_patterns[:10]:
            print(f"  [C{pattern['cluster_id']:>3}] Count: {pattern['count']:>4} ({pattern['percentage']:>5.1f}%)")
            print(f"       Template: {pattern['template']}")
            print(f"       ECUs: {', '.join(pattern['ecus'][:3])}")
            print(f"       Apps: {', '.join(pattern['app_ids'][:3])}\n")
        
        print(f"\nRare Patterns ({len(rare_patterns)} patterns):\n")
        for pattern in rare_patterns[:10]:
            print(f"  [C{pattern['cluster_id']:>3}] Count: {pattern['count']:>4} ({pattern['percentage']:>5.1f}%)")
            print(f"       Template: {pattern['template']}")
            print(f"       ECUs: {', '.join(pattern['ecus'][:3])}")
            print(f"       Apps: {', '.join(pattern['app_ids'][:3])}\n")
        
        print(f"Statistics:")
        print(f"  Total log lines: {self.total_lines}")
        print(f"  Total patterns: {len(clusters_sorted)}")
        
        # Calculate unique ECUs and Apps (handle empty case)
        if clusters_sorted:
            all_ecus = set.union(*[self.dlt_metadata.get(c.cluster_id, {}).get('ecus', set()) for c in clusters_sorted])
            all_apps = set.union(*[self.dlt_metadata.get(c.cluster_id, {}).get('app_ids', set()) for c in clusters_sorted])
            print(f"  Unique ECUs: {len(all_ecus)}")
            print(f"  Unique Apps: {len(all_apps)}")
        else:
            print(f"  Unique ECUs: 0")
            print(f"  Unique Apps: 0")
        
        # LLM analysis
        if self.use_llm and rare_patterns:
            print("\n" + "=" * 80)
            print("LLM ANALYSIS")
            print("=" * 80 + "\n")
            
            llm_analysis = self.llm_analyzer.analyze_rare_patterns(rare_patterns[:5], self.total_lines)
            print(llm_analysis)
        
        return {"frequent": frequent_patterns, "rare": rare_patterns}
    
    def store_cluster_metadata(self):
        """
        Store DLT cluster metadata in ChromaDB WITHOUT generating AI insights.
        Includes DLT-specific metadata (ECUs, Application IDs).
        """
        
        # Always get chroma service for storage
        chroma_service = get_chroma_service()
        
        print("\n" + "=" * 80)
        print("STORING DLT CLUSTER METADATA IN CHROMADB")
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
            
            # Get DLT metadata for this cluster
            dlt_info = self.dlt_metadata.get(int(cluster_id), {})
            ecus = list(dlt_info.get('ecus', []))
            app_ids = list(dlt_info.get('app_ids', []))
            
            # ChromaDB only accepts scalar values (str, int, float, bool, None)
            # Convert lists to comma-separated strings
            ecus_str = ', '.join(ecus[:5]) if ecus else ""
            app_ids_str = ', '.join(app_ids[:5]) if app_ids else ""
            
            # Store basic cluster info WITHOUT generating Gemini insights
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
                        "ai_analyzed": False,
                        "format": "dlt",
                        "ecus": ecus_str,  # Store as comma-separated string
                        "app_ids": app_ids_str,  # Store as comma-separated string
                        "ecu_count": len(ecus),  # Store count as integer
                        "app_id_count": len(app_ids)  # Store count as integer
                    }
                )
                
                if success:
                    print(f"[STORED] DLT Cluster {cluster_id} (ECUs: {len(ecus)}, Apps: {len(app_ids)})")
                    clusters_stored += 1
                    
            except Exception as e:
                print(f"[ERROR] Exception storing Cluster {cluster_id}: {str(e)}")
        
        print(f"\n[COMPLETE] Stored {clusters_stored} DLT cluster metadata entries")
        
        return {
            "clusters_stored": clusters_stored,
            "total_clusters": len(clusters_sorted)
        }
    
    def refine_top_clusters(self):
        """LLM refinement of top clusters"""
        
        if not self.use_llm:
            return
        
        print("\n" + "=" * 80)
        print("LLM CLUSTER REFINEMENT")
        print("=" * 80 + "\n")
        
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        for cluster in clusters_sorted[:2]:  # Top 2
            cluster_id = cluster.cluster_id
            template = cluster.get_template()
            samples = self.log_lines_by_cluster.get(cluster_id, [])[:3]
            
            print(f"Refining Cluster {cluster_id} (Count: {cluster.size})...")
            refinement = self.llm_analyzer.refine_cluster_template(template, samples, cluster_id)
            print(f"{refinement}\n")
    
    def export_dlt_results(self, output_file="dlt_structured_logs.json"):
        """Export DLT analysis results"""
        
        clusters_sorted = sorted(
            self.template_miner.drain.clusters,
            key=lambda x: x.size,
            reverse=True
        )
        
        structured_data = {
            "total_lines": self.total_lines,
            "total_patterns": len(clusters_sorted),
            "dlt_format": True,
            "templates": []
        }
        
        for cluster in clusters_sorted:
            cid = cluster.cluster_id
            structured_data["templates"].append({
                "template": cluster.get_template(),
                "count": cluster.size,
                "cluster_id": cid,
                "ecus": list(self.dlt_metadata.get(cid, {}).get('ecus', [])),
                "app_ids": list(self.dlt_metadata.get(cid, {}).get('app_ids', [])),
                "example_logs": self.log_lines_by_cluster.get(cid, [])[:3]
            })
        
        output_path = Path(__file__).parent.parent.parent / "other" / output_file
        with open(output_path, "w") as f:
            json.dump(structured_data, f, indent=2)
        
        print(f"\n[EXPORT] DLT results exported to {output_path}")


if __name__ == "__main__":
    import sys
    
    # This is for standalone testing only
    # When used via API, files are uploaded through the frontend
    print("=" * 80)
    print("NOTE: DLT Parser is designed to be used via the FastAPI backend.")
    print("Upload DLT log files through the web interface at http://localhost:5174")
    print("=" * 80)
    print("\nTo test standalone, provide a DLT CSV file path as argument:")
    print("  python -m src.custom.dlt_parser /path/to/your/dlt_logs.csv")
    
    # Check if a file path was provided as command line argument
    if len(sys.argv) > 1:
        dlt_log_file = sys.argv[1]
        print(f"\nProcessing DLT log file: {dlt_log_file}\n")
        
        # Initialize parser
        parser = DLTLogParser(use_llm=True)
        
        # Parse DLT logs
        parser.parse_dlt_logs(dlt_log_file)
        
        # Analyze patterns
        parser.analyze_patterns()
        
        # Refine with LLM
        parser.refine_top_clusters()
        
        # Export results
        parser.export_dlt_results()
    else:
        print("\nNo DLT log file provided. Exiting...")
