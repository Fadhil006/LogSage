"""
Data Cleaning Module for Log Files
Handles various data quality issues before parsing
"""

import re
from typing import List, Tuple, Dict

class LogDataCleaner:
    """Clean and preprocess log data before parsing"""
    
    def __init__(self):
        self.stats = {
            "total_lines": 0,
            "empty_lines": 0,
            "duplicate_lines": 0,
            "malformed_lines": 0,
            "cleaned_lines": 0,
            "encoding_errors": 0
        }
    
    def clean_log_file(self, file_path: str, output_path: str = None) -> Tuple[str, Dict]:
        """
        Clean a log file and optionally save to new file
        
        Args:
            file_path: Path to input log file
            output_path: Path to save cleaned file (optional)
            
        Returns:
            Tuple of (cleaned_content, stats_dict)
        """
        print("\n" + "=" * 80)
        print("DATA CLEANING")
        print("=" * 80 + "\n")
        
        cleaned_lines = []
        seen_lines = set()
        
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                self.stats["total_lines"] += 1
                
                # Skip empty lines
                if not line.strip():
                    self.stats["empty_lines"] += 1
                    continue
                
                # Clean the line
                cleaned_line = self._clean_line(line)
                
                if not cleaned_line:
                    self.stats["malformed_lines"] += 1
                    continue
                
                # Remove duplicates
                if cleaned_line in seen_lines:
                    self.stats["duplicate_lines"] += 1
                    continue
                
                seen_lines.add(cleaned_line)
                cleaned_lines.append(cleaned_line)
                self.stats["cleaned_lines"] += 1
        
        cleaned_content = '\n'.join(cleaned_lines)
        
        # Save to file if output path provided
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(cleaned_content)
            print(f"[SAVED] Cleaned data saved to: {output_path}")
        
        self._print_stats()
        
        return cleaned_content, self.stats
    
    def _clean_line(self, line: str) -> str:
        """Clean individual log line"""
        # Remove null bytes
        line = line.replace('\x00', '')
        
        # Remove extra whitespace
        line = ' '.join(line.split())
        
        # Remove non-printable characters (except common ones)
        line = ''.join(char for char in line if char.isprintable() or char in '\t\n')
        
        # Normalize line endings
        line = line.strip()
        
        return line
    
    def clean_dlt_line(self, line: str, delimiter: str = '||') -> str:
        """Clean DLT format line with specific delimiter"""
        if delimiter not in line:
            return self._clean_line(line)
        
        # Split by delimiter, clean each part, rejoin
        parts = line.split(delimiter)
        cleaned_parts = [part.strip() for part in parts]
        
        # Remove null bytes and non-printable characters
        cleaned_parts = [
            ''.join(char for char in part if char.isprintable() or char in '\t\n')
            for part in cleaned_parts
        ]
        
        return delimiter.join(cleaned_parts)
    
    def remove_sensitive_data(self, line: str) -> str:
        """Remove potentially sensitive information from logs"""
        # Remove IP addresses
        line = re.sub(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', '[IP_REDACTED]', line)
        
        # Remove email addresses
        line = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL_REDACTED]', line)
        
        # Remove potential API keys (long alphanumeric strings)
        line = re.sub(r'\b[A-Za-z0-9]{32,}\b', '[KEY_REDACTED]', line)
        
        # Remove credit card patterns
        line = re.sub(r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b', '[CARD_REDACTED]', line)
        
        # Remove phone numbers
        line = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE_REDACTED]', line)
        
        return line
    
    def normalize_timestamps(self, line: str) -> str:
        """Normalize various timestamp formats"""
        # Common timestamp patterns
        patterns = [
            # ISO format: 2024-11-01T10:00:00
            (r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}', 'ISO'),
            # Standard: 2024-11-01 10:00:00
            (r'\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}', 'STANDARD'),
            # Slash format: 2024/11/01 10:00:00
            (r'\d{4}/\d{2}/\d{2}\s+\d{2}:\d{2}:\d{2}', 'SLASH'),
        ]
        
        # Just validate, don't modify (keep original format)
        return line
    
    def fix_encoding_issues(self, line: str) -> str:
        """Fix common encoding issues"""
        # Fix UTF-8 issues
        replacements = {
            'â€™': "'",
            'â€œ': '"',
            'â€': '"',
            'â€"': '-',
            'Ã©': 'é',
            'Ã¡': 'á',
            'Ã³': 'ó',
        }
        
        for wrong, right in replacements.items():
            line = line.replace(wrong, right)
        
        return line
    
    def _print_stats(self):
        """Print cleaning statistics"""
        print("\n[CLEANING STATS]")
        print(f"  Total lines processed:  {self.stats['total_lines']}")
        print(f"  Empty lines removed:    {self.stats['empty_lines']}")
        print(f"  Duplicate lines removed: {self.stats['duplicate_lines']}")
        print(f"  Malformed lines removed: {self.stats['malformed_lines']}")
        print(f"  Cleaned lines kept:     {self.stats['cleaned_lines']}")
        
        if self.stats['total_lines'] > 0:
            clean_pct = (self.stats['cleaned_lines'] / self.stats['total_lines']) * 100
            print(f"  Clean rate:             {clean_pct:.1f}%")
        
        print()


class DLTDataCleaner(LogDataCleaner):
    """Specialized cleaner for DLT format logs"""
    
    def clean_dlt_file(self, file_path: str, delimiter: str = '||', output_path: str = None) -> Tuple[str, Dict]:
        """
        Clean DLT format file with specific delimiter
        
        Args:
            file_path: Path to input DLT file
            delimiter: Delimiter used in DLT file (default: '||')
            output_path: Path to save cleaned file (optional)
            
        Returns:
            Tuple of (cleaned_content, stats_dict)
        """
        print(f"\n[DLT CLEANING] Using delimiter: '{delimiter}'")
        
        cleaned_lines = []
        seen_lines = set()
        
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                self.stats["total_lines"] += 1
                
                # Skip empty lines
                if not line.strip():
                    self.stats["empty_lines"] += 1
                    continue
                
                # Clean the line with DLT-specific logic
                cleaned_line = self.clean_dlt_line(line, delimiter)
                
                # Validate DLT structure
                if delimiter in cleaned_line:
                    parts = cleaned_line.split(delimiter)
                    if len(parts) < 5:
                        self.stats["malformed_lines"] += 1
                        continue
                else:
                    # Not a valid DLT line
                    self.stats["malformed_lines"] += 1
                    continue
                
                # Remove duplicates
                if cleaned_line in seen_lines:
                    self.stats["duplicate_lines"] += 1
                    continue
                
                seen_lines.add(cleaned_line)
                cleaned_lines.append(cleaned_line)
                self.stats["cleaned_lines"] += 1
        
        cleaned_content = '\n'.join(cleaned_lines)
        
        # Save to file if output path provided
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(cleaned_content)
            print(f"[SAVED] Cleaned DLT data saved to: {output_path}")
        
        self._print_stats()
        
        return cleaned_content, self.stats


def quick_clean(file_path: str, is_dlt: bool = False, delimiter: str = '||') -> str:
    """
    Quick clean function for use in parsers
    
    Args:
        file_path: Path to log file
        is_dlt: Whether file is DLT format
        delimiter: DLT delimiter if applicable
        
    Returns:
        Path to cleaned file (same as input, cleaned in-place)
    """
    if is_dlt:
        cleaner = DLTDataCleaner()
        cleaner.clean_dlt_file(file_path, delimiter)
    else:
        cleaner = LogDataCleaner()
        cleaner.clean_log_file(file_path)
    
    return file_path


if __name__ == "__main__":
    # Example usage
    print("=" * 80)
    print("Log Data Cleaner - Standalone Mode")
    print("=" * 80)
    print("\nThis module is designed to be imported and used by parsers.")
    print("For standalone testing, provide a file path as argument.\n")
    
    import sys
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        is_dlt = 'dlt' in file_path.lower()
        
        if is_dlt:
            cleaner = DLTDataCleaner()
            content, stats = cleaner.clean_dlt_file(file_path, delimiter='||')
        else:
            cleaner = LogDataCleaner()
            content, stats = cleaner.clean_log_file(file_path)
        
        print(f"\n[SUCCESS] Cleaned {stats['cleaned_lines']} lines")
        print(f"[PREVIEW] First 3 cleaned lines:")
        for i, line in enumerate(content.split('\n')[:3], 1):
            print(f"  {i}. {line[:80]}...")
