#!/usr/bin/env python
"""
Server startup script that allows running from inside the backend directory
with relative imports.
"""

import os
import sys
import subprocess
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the parent directory (project root)
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
backend_dir = os.path.dirname(os.path.abspath(__file__))

# Change to parent directory and run the server with proper module path
os.chdir(parent_dir)

# Run uvicorn with the proper module path
cmd = [
    sys.executable, '-m', 'uvicorn', 'backend.main:app',
    '--host', '127.0.0.1',
    '--port', '8000',
    '--reload'
]

print(f"Starting server from: {parent_dir}")
print(f"Running command: {' '.join(cmd)}")

try:
    subprocess.run(cmd)
except KeyboardInterrupt:
    print("\nServer stopped.")