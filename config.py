"""
config.py
-----------
Central configuration file for the Travel Reimbursement Approval Agent.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ===========================
# OpenAI Configuration
# ===========================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# LLM Model
LLM_MODEL = "gpt-4o-mini"

# Temperature for deterministic responses
TEMPERATURE = 0.0


# ===========================
# Embedding Configuration
# ===========================

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# ===========================
# Vector Database
# ===========================

VECTOR_DB_DIR = "vector_db"

COLLECTION_NAME = "travel_policy"


# ===========================
# Policy File
# ===========================

POLICY_FILE = "data/policy.txt"


# ===========================
# Supporting Data Files
# ===========================

LIMITS_FILE = "data/limits.json"

APPROVAL_MATRIX_FILE = "data/approval_matrix.json"

CLAIMS_FILE = "data/sample_claims.json"

RECEIPTS_FILE = "data/receipts.json"


# ===========================
# Text Chunking
# ===========================

CHUNK_SIZE = 500

CHUNK_OVERLAP = 50


# ===========================
# Retrieval Configuration
# ===========================

TOP_K_RESULTS = 3


# ===========================
# Confidence Threshold
# ===========================

CONFIDENCE_THRESHOLD = 0.75


# ===========================
# Output Directory
# ===========================

OUTPUT_DIR = "outputs"


# ===========================
# Logging
# ===========================

LOG_LEVEL = "INFO"


# ===========================
# Agent Settings
# ===========================

ENABLE_DUPLICATE_CHECK = True

ENABLE_RECEIPT_VALIDATION = True

ENABLE_POLICY_LOOKUP = True

ENABLE_LIMIT_CHECK = True

ENABLE_APPROVAL_CHECK = True

ENABLE_OUTPUT_VALIDATION = True