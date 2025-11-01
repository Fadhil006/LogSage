"""
Log Format Detector - Automatically detects if a log file is DLT format or standard text logs
"""

import csv
import io

def is_dlt_format(file_path):
    """
    Detect if a log file is in DLT (Diagnostic Log and Trace) CSV format
    
    DLT format indicators:
    - CSV file with headers: Timestamp, Index, ECU, Application ID, Log Message
    - Or tab-separated with at least 5 columns
    
    Returns: (is_dlt: bool, format_type: str)
    """
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            # Read first few lines
            first_lines = [f.readline() for _ in range(5)]
            
            if not first_lines or not first_lines[0]:
                return False, "empty"
            
            # Check for CSV with DLT headers
            first_line = first_lines[0].strip()
            
            # Common DLT CSV headers
            dlt_indicators = [
                'timestamp', 'index', 'ecu', 'application', 'log message',
                'Timestamp', 'Index', 'ECU', 'Application ID', 'Log Message',
                'Time', 'APID', 'CTID', 'Message'  # Alternative DLT formats
            ]
            
            # Check if first line contains DLT column names
            first_line_lower = first_line.lower()
            dlt_header_count = sum(1 for indicator in dlt_indicators if indicator.lower() in first_line_lower)
            
            if dlt_header_count >= 3:  # At least 3 DLT columns detected
                # Verify it's actually parseable as CSV
                try:
                    f.seek(0)
                    reader = csv.DictReader(f)
                    first_row = next(reader, None)
                    if first_row:
                        # Check if we have message-like column
                        message_cols = ['Log Message', 'message', 'Message', 'Payload']
                        has_message = any(col in first_row for col in message_cols)
                        if has_message:
                            return True, "dlt_csv"
                except:
                    pass
            
            # Check for tab-separated DLT format (5+ columns)
            if '\t' in first_line:
                tab_count = first_line.count('\t')
                if tab_count >= 4:  # At least 5 columns
                    # Verify second line also has similar structure
                    if len(first_lines) > 1 and first_lines[1].count('\t') >= 4:
                        return True, "dlt_tsv"
            
            # If no DLT indicators found, it's standard text logs
            return False, "text"
            
    except Exception as e:
        print(f"Error detecting format: {e}")
        return False, "text"  # Default to text logs


def get_parser_for_file(file_path, use_llm=True):
    """
    Automatically select the right parser based on file format
    
    Returns: (parser_instance, format_type)
    """
    from dlt_parser import DLTLogParser
    from enhanced_parser import EnhancedLogParser
    
    is_dlt, format_type = is_dlt_format(file_path)
    
    if is_dlt:
        print(f"🔍 Detected DLT format ({format_type})")
        return DLTLogParser(use_llm=use_llm), format_type
    else:
        print(f"🔍 Detected standard text log format")
        return EnhancedLogParser(use_llm=use_llm), format_type
