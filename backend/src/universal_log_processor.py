"""
Universal Log Processor
Cleans, parses, and formats log data from any type of file into a standardized JSON structure.
"""

import re
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
from pathlib import Path


class UniversalLogProcessor:
    """
    Processes logs from any format (DLT, standard text, unclean) into a universal JSON structure.
    """
    
    # Common log level patterns
    LOG_LEVELS = ['FATAL', 'CRITICAL', 'ERROR', 'WARN', 'WARNING', 'INFO', 'DEBUG', 'TRACE', 'NOTICE']
    
    # Date/time patterns (most common first for performance)
    TIMESTAMP_PATTERNS = [
        # ISO 8601 variants
        (r'(\d{4}[-/]\d{2}[-/]\d{2}[T\s]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)', '%Y-%m-%d %H:%M:%S'),
        # YYYY-MM-DD HH:MM:SS
        (r'(\d{4}[-/]\d{2}[-/]\d{2}\s+\d{2}:\d{2}:\d{2})', '%Y-%m-%d %H:%M:%S'),
        # DD/MM/YYYY HH:MM:SS
        (r'(\d{2}[-/]\d{2}[-/]\d{4}\s+\d{2}:\d{2}:\d{2})', '%d-%m-%Y %H:%M:%S'),
        # MMM DD HH:MM:SS (syslog)
        (r'([A-Za-z]{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})', '%b %d %H:%M:%S'),
        # [YYYY-MM-DD HH:MM:SS]
        (r'\[(\d{4}[-/]\d{2}[-/]\d{2}\s+\d{2}:\d{2}:\d{2}(?:\.\d+)?)\]', '%Y-%m-%d %H:%M:%S'),
        # HH:MM:SS only
        (r'^(\d{2}:\d{2}:\d{2}(?:\.\d+)?)', '%H:%M:%S'),
        # Timestamp in milliseconds
        (r'(\d{13})', 'timestamp_ms'),
        # Timestamp in seconds
        (r'(\d{10})', 'timestamp_s'),
    ]
    
    def __init__(self):
        self.processed_logs = []
        self.templates_map = {}
        self.template_counter = 0
        self.anomalies = []
        
    def clean_line(self, line: str) -> str:
        """Clean a single log line."""
        if not line:
            return ""
        
        # Remove null bytes and control characters (except newlines and tabs)
        line = re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f]', '', line)
        
        # Normalize whitespace
        line = ' '.join(line.split())
        
        return line.strip()
    
    def extract_timestamp(self, line: str) -> Optional[str]:
        """Extract and normalize timestamp from log line."""
        # Special handling for DLT format with || delimiter (Date||Time||...)
        if '||' in line:
            parts = line.split('||')
            if len(parts) >= 2:
                date_part = parts[0].strip()
                time_part = parts[1].strip()
                # Combine date and time, remove milliseconds
                combined = f"{date_part} {time_part.split('.')[0]}"
                try:
                    # Try to parse DLT datetime format
                    dt = datetime.strptime(combined, '%Y/%m/%d %H:%M:%S')
                    return dt.strftime('%Y-%m-%d %H:%M:%S')
                except:
                    pass
        
        for pattern, fmt in self.TIMESTAMP_PATTERNS:
            match = re.search(pattern, line)
            if match:
                timestamp_str = match.group(1)
                
                try:
                    # Handle Unix timestamps
                    if fmt == 'timestamp_ms':
                        dt = datetime.fromtimestamp(int(timestamp_str) / 1000)
                        return dt.strftime('%Y-%m-%d %H:%M:%S')
                    elif fmt == 'timestamp_s':
                        dt = datetime.fromtimestamp(int(timestamp_str))
                        return dt.strftime('%Y-%m-%d %H:%M:%S')
                    
                    # Parse regular datetime formats
                    # Handle ISO 8601 with timezone
                    if 'T' in timestamp_str or 'Z' in timestamp_str or '+' in timestamp_str[-6:]:
                        # Remove timezone info for simplicity
                        timestamp_str = re.sub(r'[+-]\d{2}:?\d{2}$|Z$', '', timestamp_str)
                        timestamp_str = timestamp_str.replace('T', ' ')
                    
                    # Remove milliseconds if present
                    timestamp_str = re.sub(r'\.\d+', '', timestamp_str)
                    
                    # Try to parse with the format
                    try:
                        dt = datetime.strptime(timestamp_str, fmt)
                    except:
                        # Try parsing without format (let datetime figure it out)
                        from dateutil import parser
                        dt = parser.parse(timestamp_str)
                    
                    # If only time (no date), use today's date
                    if fmt == '%H:%M:%S':
                        today = datetime.now().date()
                        dt = datetime.combine(today, dt.time())
                    
                    return dt.strftime('%Y-%m-%d %H:%M:%S')
                    
                except Exception as e:
                    continue
        
        return None
    
    def extract_log_level(self, line: str) -> str:
        """Extract log level from line."""
        line_upper = line.upper()
        
        for level in self.LOG_LEVELS:
            # Look for level as whole word
            if re.search(rf'\b{level}\b', line_upper):
                # Normalize WARNING to WARN
                if level == 'WARNING':
                    return 'WARN'
                return level
        
        return '-'
    
    def extract_source(self, line: str) -> str:
        """Extract source/module/service name from line."""
        # Special handling for DLT format with || delimiter
        # Format: Date||Time||Index||ECU||AppID||Message
        if '||' in line:
            parts = line.split('||')
            if len(parts) >= 5:
                ecu = parts[3].strip()
                app_id = parts[4].strip()
                # Combine ECU and AppID as source
                if ecu and app_id:
                    return f"{ecu}/{app_id}"
                elif ecu:
                    return ecu
                elif app_id:
                    return app_id
        
        # Common source patterns
        patterns = [
            r'\[([a-zA-Z0-9_-]+(?:[-.]service)?)\]',  # [service-name]
            r'<([a-zA-Z0-9_-]+)>',  # <service-name>
            r'\b([a-zA-Z0-9_-]+\.(?:py|java|js|cpp|c))\b',  # filename.ext
            r'\b([a-zA-Z0-9_-]+(?:-service|-worker|-api))\b',  # service-worker
            r'ECU[:\s]+([A-Z0-9]+)',  # ECU: name
            r'APID[:\s]+([A-Z0-9]+)',  # APID: name
        ]
        
        for pattern in patterns:
            match = re.search(pattern, line)
            if match:
                return match.group(1)
        
        return '-'
    
    def generate_template(self, message: str) -> str:
        """Generate a template ID for the message pattern."""
        # Normalize message for template matching
        # Replace numbers with <NUM>
        normalized = re.sub(r'\b\d+(?:\.\d+)?\b', '<NUM>', message)
        # Replace IPs with <IP>
        normalized = re.sub(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', '<IP>', normalized)
        # Replace UUIDs/IDs with <ID>
        normalized = re.sub(r'\b[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\b', '<ID>', normalized, flags=re.IGNORECASE)
        normalized = re.sub(r'\b[A-Z0-9]{20,}\b', '<ID>', normalized)
        # Replace file paths with <PATH>
        normalized = re.sub(r'[/\\][\w/\\.-]+', '<PATH>', normalized)
        # Replace URLs with <URL>
        normalized = re.sub(r'https?://[^\s]+', '<URL>', normalized)
        
        # Check if we've seen this pattern before
        if normalized in self.templates_map:
            return self.templates_map[normalized]
        
        # Create new template ID
        self.template_counter += 1
        template_id = f"Template_{self.template_counter:03d}"
        self.templates_map[normalized] = template_id
        
        return template_id
    
    def extract_message(self, line: str, timestamp: str, level: str, source: str) -> str:
        """Extract the core message, removing metadata."""
        message = line
        
        # Special handling for DLT format with || delimiter
        # Format: Date||Time||Index||ECU||AppID||Message
        if '||' in line:
            parts = line.split('||')
            if len(parts) >= 6:
                # Message is everything from the 6th part onwards
                message = '||'.join(parts[5:]).strip()
                return message or '-'
        
        # Remove timestamp
        if timestamp and timestamp != '-':
            for pattern, _ in self.TIMESTAMP_PATTERNS:
                message = re.sub(pattern, '', message)
        
        # Remove log level
        if level != '-':
            message = re.sub(rf'\b{level}\b', '', message, flags=re.IGNORECASE)
            message = re.sub(rf'\b{level.lower()}\b', '', message)
        
        # Remove source if it's wrapped in brackets
        if source != '-':
            message = re.sub(rf'\[{re.escape(source)}\]', '', message)
            message = re.sub(rf'<{re.escape(source)}>', '', message)
        
        # Remove common prefixes
        message = re.sub(r'^[\[\](){}<>:|\s-]+', '', message)
        
        # Clean up whitespace
        message = ' '.join(message.split())
        
        return message.strip() or '-'
    
    def detect_anomaly(self, log_entry: Dict[str, str]) -> bool:
        """Detect if a log entry is anomalous."""
        # Simple heuristic: ERROR/FATAL level logs are anomalies
        if log_entry['level'] in ['ERROR', 'FATAL', 'CRITICAL']:
            return True
        
        # Very long messages might be anomalies
        if len(log_entry['message']) > 500:
            return True
        
        return False
    
    def process_file(self, file_path: str, file_type: str = 'auto') -> Dict[str, Any]:
        """
        Process a log file and return structured JSON output.
        
        Args:
            file_path: Path to the log file
            file_type: 'auto', 'dlt', 'standard', or 'custom'
        
        Returns:
            Dictionary with processed logs and summary
        """
        start_time = datetime.now()
        
        self.processed_logs = []
        self.templates_map = {}
        self.template_counter = 0
        self.anomalies = []
        
        # Detect file type if auto
        if file_type == 'auto':
            file_type = self._detect_file_type(file_path)
        
        # Read and process file
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            
            # Process each line
            for line_num, line in enumerate(lines, 1):
                cleaned_line = self.clean_line(line)
                
                # Skip empty lines
                if not cleaned_line:
                    continue
                
                # Extract fields
                timestamp = self.extract_timestamp(cleaned_line) or '-'
                level = self.extract_log_level(cleaned_line)
                source = self.extract_source(cleaned_line)
                message = self.extract_message(cleaned_line, timestamp, level, source)
                
                # Generate template
                template = self.generate_template(message)
                
                # Create log entry
                log_entry = {
                    "timestamp": timestamp,
                    "level": level,
                    "source": source,
                    "template": template,
                    "message": message
                }
                
                # Check for anomalies
                if self.detect_anomaly(log_entry):
                    self.anomalies.append(line_num)
                
                self.processed_logs.append(log_entry)
            
            # Calculate processing time
            end_time = datetime.now()
            processing_time = (end_time - start_time).total_seconds()
            
            # Build result
            result = {
                "logs": self.processed_logs,
                "summary": {
                    "total_logs": len(self.processed_logs),
                    "templates_detected": len(self.templates_map),
                    "anomalies_found": len(self.anomalies),
                    "file_type": file_type.upper(),
                    "processing_time": f"{processing_time:.2f}s"
                }
            }
            
            return result
            
        except Exception as e:
            return {
                "error": f"Failed to process file: {str(e)}",
                "logs": [],
                "summary": {
                    "total_logs": 0,
                    "templates_detected": 0,
                    "anomalies_found": 0,
                    "file_type": "UNKNOWN",
                    "processing_time": "0s"
                }
            }
    
    def _detect_file_type(self, file_path: str) -> str:
        """Detect the type of log file."""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                first_lines = [f.readline() for _ in range(5)]
            
            content = ''.join(first_lines)
            
            # Check for DLT indicators
            if '||' in content and content.count('||') > 3:
                return 'dlt'
            
            if 'ECU' in content or 'APID' in content:
                return 'dlt'
            
            # Check for structured logs
            if re.search(r'\d{4}[-/]\d{2}[-/]\d{2}', content):
                return 'standard'
            
            return 'custom'
            
        except:
            return 'unknown'
    
    def process_string(self, log_data: str) -> Dict[str, Any]:
        """Process log data from a string instead of a file."""
        # Create temporary file
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log') as f:
            f.write(log_data)
            temp_path = f.name
        
        try:
            result = self.process_file(temp_path)
            return result
        finally:
            # Clean up temp file
            Path(temp_path).unlink(missing_ok=True)


def process_log_file(file_path: str, file_type: str = 'auto') -> Dict[str, Any]:
    """
    Convenience function to process a log file.
    
    Args:
        file_path: Path to the log file
        file_type: 'auto', 'dlt', 'standard', or 'custom'
    
    Returns:
        Dictionary with processed logs and summary in JSON format
    """
    processor = UniversalLogProcessor()
    return processor.process_file(file_path, file_type)


if __name__ == "__main__":
    # Test with a sample file
    import sys
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        result = process_log_file(file_path)
        print(json.dumps(result, indent=2))
    else:
        print("Usage: python universal_log_processor.py <log_file_path>")
