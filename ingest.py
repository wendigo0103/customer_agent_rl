#!/usr/bin/env python3
"""
Convenient wrapper script to run document ingestion.

Usage:
    python ingest.py              # Ingest documents from docs/ folder
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

if __name__ == "__main__":
    from src.ingest_docs import main
    main()
