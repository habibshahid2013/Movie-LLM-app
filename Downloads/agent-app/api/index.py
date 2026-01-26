import sys
import os

# Add the parent directory (project root) to sys.path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from backend.main import app

# Vercel looks for a variable named 'app' or 'handler'
# We import the initialized FastAPI app from backend.main
