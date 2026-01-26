#!/bin/bash
# Run the backend server from the backend directory
# This script allows you to run from the backend directory while using proper package structure

cd ..

# Run the server with the proper module path
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload