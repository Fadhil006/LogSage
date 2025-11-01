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
    - Or custom delimiter (||) with consistent structure
    
    Returns: (is_dlt: bool, format_type: str)
    """
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            # Read first few lines
            first_lines = [f.readline() for _ in range(10)]
            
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
            
            # Check for custom delimiter (||) - DLT format
            if '||' in first_line:
                # Count || separators - DLT should have consistent structure (4-6 columns)
                pipe_count = first_line.count('||')
                if pipe_count >= 3:  # At least 4 fields
                    # Verify multiple lines have similar structure
                    consistent_count = 0
                    for line in first_lines[1:6]:  # Check next 5 lines
                        if line.strip() and abs(line.count('||') - pipe_count) <= 1:
                            consistent_count += 1
                    
                    if consistent_count >= 3:  # At least 3 lines with similar structure
                        print(f"   ℹ Detected custom delimiter '||' with {pipe_count + 1} columns")
                        return True, "dlt_custom"
            
            # Check for tab-separated DLT format (5+ columns)
            if '\t' in first_line:
                tab_count = first_line.count('\t')
                if tab_count >= 4:  # At least 5 columns
                    # Verify second line also has similar structure
                    if len(first_lines) > 1 and first_lines[1].count('\t') >= 4:
                        return True, "dlt_tsv"
            
            # Check for consistent multi-column structure with commas or spaces
            # DLT files typically have 5+ fields per line consistently
            if ',' in first_line or '  ' in first_line:
                # Sample multiple lines to check consistency
                field_counts = []
                for line in first_lines[:8]:
                    if not line.strip():
                        continue
                    # Count potential field separators
                    comma_count = line.count(',')
                    space_count = len([s for s in line.split() if s])
                    field_counts.append(max(comma_count, space_count))
                
                if field_counts:
                    avg_fields = sum(field_counts) / len(field_counts)
                    # If consistently 5+ fields and low variance, likely DLT
                    if avg_fields >= 5 and max(field_counts) - min(field_counts) <= 2:
                        # Check if lines look structured (not free-form text)
                        structured_count = 0
                        for line in first_lines[:8]:
                            # DLT lines typically start with timestamp or have consistent format
                            if line and (line[0].isdigit() or line.startswith('[')):
                                structured_count += 1
                        
                        if structured_count >= 5:
                            print(f"   ℹ Detected structured format with ~{int(avg_fields)} fields, treating as DLT")
                            return True, "dlt_structured"
            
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
