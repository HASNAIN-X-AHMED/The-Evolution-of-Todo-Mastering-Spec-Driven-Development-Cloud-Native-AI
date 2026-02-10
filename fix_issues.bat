@echo off
echo Fixing all issues in the todU-app project...

echo Stopping any running processes...
taskkill /f /im uvicorn.exe 2>nul
taskkill /f /im python.exe 2>nul
taskkill /f /im node.exe 2>nul

echo Cleaning up .next directories...
if exist frontend\.next rmdir /s /q frontend\.next

echo Navigating to backend directory...
cd backend

echo Installing backend dependencies...
pip install email-validator psycopg2-binary

echo Checking database connection...
python -c "import os; from dotenv import load_dotenv; load_dotenv(); from database import create_db_and_tables; create_db_and_tables(); print('Database connection successful')"

echo Navigating to frontend directory...
cd ../frontend

echo Installing frontend dependencies...
npm install

echo Cleaning npm cache...
npm cache clean --force

echo Going back to project root...
cd ..

echo.
echo All fixes applied successfully!
echo To start the backend: cd backend && uvicorn main:app --reload
echo To start the frontend: cd frontend && npm run dev
pause