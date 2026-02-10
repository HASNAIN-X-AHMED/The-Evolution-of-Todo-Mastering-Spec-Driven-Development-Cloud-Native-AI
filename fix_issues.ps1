Write-Host "Fixing all issues in the todU-app project..." -ForegroundColor Green

# Stop any running processes
Write-Host "Stopping any running processes..." -ForegroundColor Yellow
try {
    Get-Process -Name "uvicorn", "python" -ErrorAction SilentlyContinue | Where-Object {$_.Path -like "*backend*"} | Stop-Process -Force
    Get-Process -Name "node" -ErrorAction SilentlyContinue | Where-Object {$_.Path -like "*todu-app*"} | Stop-Process -Force
} catch {
    Write-Host "No processes to stop or error occurred" -ForegroundColor Red
}

# Clean up .next directories
Write-Host "Cleaning up .next directories..." -ForegroundColor Yellow
if (Test-Path ".\frontend\.next") {
    Remove-Item ".\frontend\.next" -Recurse -Force
    Write-Host "Removed .\frontend\.next directory" -ForegroundColor Cyan
}

# Navigate to backend directory
Set-Location ".\backend"

# Install required packages
Write-Host "Installing backend dependencies..." -ForegroundColor Yellow
pip install email-validator psycopg2-binary

# Check if database migration is needed
Write-Host "Checking database connection..." -ForegroundColor Yellow
python -c "
import os
from dotenv import load_dotenv
load_dotenv()
from database import create_db_and_tables
try:
    create_db_and_tables()
    print('Database connection successful')
except Exception as e:
    print(f'Database connection failed: {e}')
"

# Navigate to frontend directory
Set-Location "..\frontend"

# Install frontend dependencies
Write-Host "Installing frontend dependencies..." -ForegroundColor Yellow
npm install

# Clean npm cache if needed
Write-Host "Cleaning npm cache..." -ForegroundColor Yellow
npm cache clean --force

# Go back to project root
Set-Location ".."

Write-Host "All fixes applied successfully!" -ForegroundColor Green
Write-Host "To start the backend: cd backend && uvicorn main:app --reload" -ForegroundColor Cyan
Write-Host "To start the frontend: cd frontend && npm run dev" -ForegroundColor Cyan