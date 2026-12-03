import os
import sys

# Make skills/ai-wrapped/scripts importable as the package root for tests.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "ai-wrapped", "scripts"))
