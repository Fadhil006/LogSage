#!/usr/bin/env python3
"""
Test script for Universal Log Processor
Demonstrates processing logs.txt and outputs clean JSON
"""

import sys
import json
from pathlib import Path

# Add backend/src to path
sys.path.insert(0, str(Path(__file__).parent / 'backend' / 'src'))

from universal_log_processor import UniversalLogProcessor


def main():
    # Path to logs.txt
    logs_path = Path(__file__).parent / 'logs.txt'
    
    if not logs_path.exists():
        print(f"Error: {logs_path} not found")
        return
    
    print("=" * 80)
    print("UNIVERSAL LOG PROCESSOR - TEST")
    print("=" * 80)
    print(f"\n📁 Processing: {logs_path}\n")
    
    # Create processor
    processor = UniversalLogProcessor()
    
    # Process the file
    result = processor.process_file(str(logs_path), file_type='auto')
    
    # Print summary first
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    summary = result['summary']
    print(f"Total Logs:         {summary['total_logs']}")
    print(f"Templates Detected: {summary['templates_detected']}")
    print(f"Anomalies Found:    {summary['anomalies_found']}")
    print(f"File Type:          {summary['file_type']}")
    print(f"Processing Time:    {summary['processing_time']}")
    
    # Print first 10 logs as sample
    print("\n" + "=" * 80)
    print("SAMPLE LOGS (First 10)")
    print("=" * 80)
    print(json.dumps(result['logs'][:10], indent=2))
    
    # Print anomaly breakdown
    anomalies = [log for log in result['logs'] if log['level'] in ['ERROR', 'FATAL', 'CRITICAL']]
    if anomalies:
        print("\n" + "=" * 80)
        print(f"ANOMALIES ({len(anomalies)} found)")
        print("=" * 80)
        print(json.dumps(anomalies[:5], indent=2))
    
    # Print template distribution
    print("\n" + "=" * 80)
    print("TEMPLATE DISTRIBUTION (Top 10)")
    print("=" * 80)
    template_counts = {}
    for log in result['logs']:
        template = log['template']
        template_counts[template] = template_counts.get(template, 0) + 1
    
    sorted_templates = sorted(template_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    for template, count in sorted_templates:
        percentage = (count / summary['total_logs']) * 100
        print(f"{template}: {count} ({percentage:.1f}%)")
    
    # Save full output to file
    output_path = Path(__file__).parent / 'processed_logs.json'
    with open(output_path, 'w') as f:
        json.dump(result, f, indent=2)
    
    print(f"\n✅ Full output saved to: {output_path}")
    print("\n" + "=" * 80)


if __name__ == "__main__":
    main()
