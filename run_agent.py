#!/usr/bin/env python3
"""
Convenient wrapper script to run the AI Customer Support System.

Usage:
    python run_agent.py              # Start the interactive chat
    python run_agent.py --help       # Show help options
    python run_agent.py --debug      # Run with debug logging
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

if __name__ == "__main__":
    from src.cli_interface import main
    main()
