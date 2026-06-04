"""
Configuration — All app settings in one place.
Credentials are loaded from Streamlit secrets (for cloud deployment)
or from .streamlit/secrets.toml (for local development).
"""

import streamlit as st

# ── LLM Credentials (loaded from Streamlit secrets) ─────────────
BASE_URL = st.secrets["BASE_URL"]
API_KEY = st.secrets["API_KEY"]
MODEL_NAME = st.secrets["MODEL_NAME"]

# ── Embedding Model ─────────────────────────────────────────────
EMBEDDING_MODEL = "nvidia/nv-embedqa-e5-v5"

# ── Chunking Settings (sized for 512-token embedding limit) ─────
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# ── Retrieval ────────────────────────────────────────────────────
RETRIEVAL_K = 4

# ── Supported File Types ────────────────────────────────────────
SUPPORTED_EXTENSIONS = {
    ".pdf": "PDF Document",
    ".docx": "Word Document",
    ".doc": "Word Document (Legacy)",
    ".txt": "Text File",
    ".csv": "CSV Spreadsheet",
    ".xlsx": "Excel Spreadsheet",
    ".xls": "Excel Spreadsheet (Legacy)",
}
