@echo off
REM Run the backend server from the backend directory
REM This script allows you to run from the backend directory while using proper package structure

cd ..

REM Run the server with the proper module path
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload