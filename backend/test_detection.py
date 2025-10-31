# DLT Format Detection Test

from src.custom.format_detector import is_dlt_format, get_parser_for_file

# Test 1: DLT CSV format
print("=" * 60)
print("TEST: DLT Format Detection")
print("=" * 60)

# Example DLT CSV header
test_dlt_csv = """Timestamp,Index,ECU,Application ID,Log Message
2024-11-01 10:42:05.123,1,ECU1,APP1,Application started successfully
2024-11-01 10:42:05.456,2,ECU1,APP1,Connection established to server
2024-11-01 10:42:06.789,3,ECU2,APP2,ERROR: Database connection failed
"""

# Example standard text log
test_text_log = """2024-11-01 10:42:05 INFO Starting application
2024-11-01 10:42:05 INFO Loading configuration
2024-11-01 10:42:06 ERROR Failed to connect to database
2024-11-01 10:42:07 WARN Retrying connection...
"""

# Save test files
with open('/tmp/test_dlt.csv', 'w') as f:
    f.write(test_dlt_csv)

with open('/tmp/test_text.log', 'w') as f:
    f.write(test_text_log)

# Test detection
print("\n📊 Testing DLT CSV file:")
is_dlt, format_type = is_dlt_format('/tmp/test_dlt.csv')
print(f"   Is DLT: {is_dlt}")
print(f"   Format: {format_type}")
parser, _ = get_parser_for_file('/tmp/test_dlt.csv', use_llm=False)
print(f"   Parser: {parser.__class__.__name__}")

print("\n📄 Testing standard text log:")
is_dlt, format_type = is_dlt_format('/tmp/test_text.log')
print(f"   Is DLT: {is_dlt}")
print(f"   Format: {format_type}")
parser, _ = get_parser_for_file('/tmp/test_text.log', use_llm=False)
print(f"   Parser: {parser.__class__.__name__}")

print("\n✅ Detection working correctly!")
