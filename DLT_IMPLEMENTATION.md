# DLT Log Parser Implementation

## Overview
LogSage now supports both **standard text logs** and **DLT (Diagnostic Log and Trace)** format logs, as required for evaluation.

## Differences Between Enhanced Parser and DLT Parser

### **Enhanced Parser** (`enhanced_parser.py`)
- **Purpose**: Parse standard text logs (BGL, HDFS, Thunderbird datasets)
- **Input Format**: Plain text log files (.log, .txt)
- **Parsing Method**: `parse_logs(log_file)` - processes raw text line by line
- **Use Case**: General-purpose log analysis from LogHub 2.0 datasets

**Key Features:**
- Simple line-by-line parsing
- No structured metadata extraction
- Direct text clustering with Drain3
- ChromaDB storage with basic metadata

---

### **DLT Parser** (`dlt_parser.py`)
- **Purpose**: Parse DLT (Diagnostic Log and Trace) format logs
- **Input Format**: CSV or TSV files with structured columns
- **Parsing Method**: `parse_dlt_logs(csv_file)` - extracts structured fields
- **Use Case**: Automotive/embedded systems diagnostic logs

**Key Features:**
- **Structured CSV Parsing**: Extracts the following DLT columns:
  - `Timestamp` (Date and Time)
  - `Index` (Log ID)
  - `ECU` (Electronic Control Unit Name)
  - `Application ID` (Application identifier)
  - `Log Message` (The actual log text)

- **DLT Metadata Tracking**: For each cluster, stores:
  - Which ECUs generated the logs
  - Which Application IDs are involved
  - Timestamp ranges

- **Fallback TSV Parsing**: Automatically handles tab-separated DLT files

- **ChromaDB Integration**: Stores DLT-specific metadata:
  ```json
  {
    "format": "dlt",
    "ecus": ["ECU1", "ECU2"],
    "app_ids": ["APP1", "APP2"]
  }
  ```

---

## Automatic Format Detection

The system now includes **automatic format detection** with three methods:

### 1. **Filename Detection** (Fastest)
If filename contains "dlt" (case-insensitive), automatically uses DLT parser:
```
my_dlt_logs.csv → DLT Parser
vehicle_dlt_data.txt → DLT Parser
standard_logs.log → Enhanced Parser
```

### 2. **CSV Header Detection**
Checks for DLT column names:
- Timestamp, Index, ECU, Application ID, Log Message
- Time, APID, CTID, Message (alternative format)

### 3. **Tab-Separated Detection**
Detects files with 5+ tab-separated columns (typical DLT format)

---

## Data Model Compliance

### **LogHub 2.0 Datasets** (Enhanced Parser)
Supports datasets from https://github.com/logpai/loghub-2.0:
- BGL (Blue Gene/L supercomputer logs)
- HDFS (Hadoop Distributed File System logs)
- Thunderbird (supercomputer logs)

### **DLT Logs** (DLT Parser) ✅ **Required for Evaluation**
DLT logs must have the following columns:
1. **Timestamp** (Date and Time)
2. **Index** (Log ID)
3. **ECU** (Name)
4. **Application ID**
5. **Log Message**

---

## Usage

### **Frontend Upload**
Users simply upload their log files - detection is automatic!

1. Files with "dlt" in name → DLT Parser
2. CSV with DLT headers → DLT Parser
3. Tab-separated with 5+ columns → DLT Parser
4. Everything else → Enhanced Parser

### **API Endpoint**
```python
POST /api/upload
Content-Type: multipart/form-data

# Automatic detection happens here:
is_dlt, format_type = is_dlt_format(temp_path)
if is_dlt:
    parser = DLTLogParser()
    parser.parse_dlt_logs(file_path)
else:
    parser = EnhancedLogParser()
    parser.parse_logs(file_path)
```

---

## DLT Parser Methods

### Core Methods (Same as Enhanced Parser)
- `__init__(use_llm=True)` - Initialize parser
- `analyze_patterns()` - Cluster analysis with DLT metadata
- `store_cluster_metadata()` - Fast ChromaDB storage (no AI)
- `template_miner` - Drain3 algorithm engine

### DLT-Specific Methods
- `parse_dlt_logs(csv_file)` - Parse structured DLT CSV
- `_parse_tsv(file_path)` - Fallback for tab-separated format
- `refine_top_clusters()` - LLM-based refinement
- `export_dlt_results()` - Export with DLT metadata

### DLT Metadata Structure
```python
self.dlt_metadata = {
    cluster_id: {
        'ecus': {'ECU1', 'ECU2', 'ECU3'},
        'app_ids': {'APP1', 'APP2'},
        'timestamps': ['2024-01-01 10:00:00', ...]
    }
}
```

---

## Dashboard Integration

### DLT Logs Display Extra Information:
- **ECU Names**: Shows which Electronic Control Units logged the pattern
- **Application IDs**: Identifies which applications are involved
- **Anomaly Detection**: Considers ECU and App ID distribution

### Example Dashboard Output:
```
Cluster 1 (Count: 245)
Template: "Engine temperature <*> degrees"
ECUs: ECU1, ECU2, ECU3
Apps: EngineControl, TempMonitor
Frequency: 12.5%
```

---

## Files Modified

1. **`backend/src/custom/dlt_parser.py`**
   - Added `store_cluster_metadata()` method
   - Added ChromaDB integration
   - Enhanced DLT metadata tracking

2. **`backend/src/custom/format_detector.py`** (from team)
   - Automatic format detection
   - CSV/TSV parsing validation

3. **`backend/api.py`**
   - Filename-based detection: checks for "dlt" in filename
   - Automatic parser selection
   - DLT metadata in API responses

4. **`src/components/UploadSection.jsx`**
   - Removed extra description text
   - Clean upload interface

---

## Testing DLT Logs

### Sample DLT CSV Format:
```csv
Timestamp,Index,ECU,Application ID,Log Message
2024-11-01 10:00:00,1,ECU1,EngineControl,Engine started successfully
2024-11-01 10:00:01,2,ECU1,EngineControl,Temperature reading: 75 degrees
2024-11-01 10:00:02,3,ECU2,BrakeSystem,Brake pressure normal
```

### Testing Steps:
1. Name file with "dlt": `vehicle_dlt_logs.csv`
2. Upload through web interface
3. System automatically detects DLT format
4. Dashboard displays ECU and Application ID information

---

## Evaluation Readiness

✅ **DLT Log Analysis Implemented** (Required for evaluation)
✅ **Automatic Format Detection** (Filename, CSV headers, TSV)
✅ **DLT Metadata Tracking** (ECU, Application ID, Timestamps)
✅ **ChromaDB Integration** (DLT-specific metadata storage)
✅ **LogHub 2.0 Support** (BGL, HDFS, Thunderbird datasets)
✅ **Background Indexing** (Fast dashboard display)
✅ **Professional UI** (Clean, modern interface)

---

## Summary

LogSage now intelligently handles both:
1. **Standard text logs** (LogHub 2.0 datasets) → Enhanced Parser
2. **DLT structured logs** (Required for evaluation) → DLT Parser

The system automatically detects the format and uses the appropriate parser, making it seamless for end users while meeting all evaluation requirements.
