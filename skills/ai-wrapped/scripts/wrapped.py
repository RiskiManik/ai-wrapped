#!/usr/bin/env python3
"""ai-wrapped CLI. Usage: python3 wrapped.py export.zip --year 2026 --tz +07:00 --out ai-wrapped.html"""
import os
import sys

if sys.version_info < (3, 8):
    sys.exit("ai-wrapped needs Python 3.8 or newer")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ai_wrapped.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
