import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Gemini API Key - get from environment variable or use default
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyATm1pk3kn28mCc_icpdeZxXh3kG_WqBWc")

# LLM settings
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-2.5-flash")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.7"))

# Chroma DB settings
CHROMA_PERSIST_DIR = "./chroma_db"
CHROMA_COLLECTION_NAME = "log_analysis"

# Model settings
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Parser settings
RARE_PATTERN_THRESHOLD = float(os.getenv("RARE_PATTERN_THRESHOLD", "0.05"))
FREQUENCY_THRESHOLD = int(os.getenv("FREQUENCY_THRESHOLD", "2"))
