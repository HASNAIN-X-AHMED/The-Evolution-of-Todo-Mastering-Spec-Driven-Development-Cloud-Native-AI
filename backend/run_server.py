#!/usr/bin/env python
# run_server.py - Script to run the backend server with proper imports

import sys
import os
import importlib.util

# Add the current directory to the path so relative imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the app directly from main
from main import app
import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)  # Changed to port 8000 to match standard