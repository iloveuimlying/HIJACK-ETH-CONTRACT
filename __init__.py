# src/__init__.py
import os
import sys

# Add the parent directory to the path so we can import utils
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# Import the stealth harvester
try:
    import utils
except ImportError:
    pass