from fastapi import FastAPI, Request, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from api.auth import router as auth_router
from api.chat import router as chat_router
from api.todos import router as todos_router
from database import create_db_and_tables
from models.domain import User, Todo  # Import from the models directory
import logging
from dotenv import load_dotenv
import os
import traceback

# Load environment variables from multiple possible locations
load_dotenv('.env')  # Current directory
load_dotenv('../.env')  # Parent directory

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Todo App API", version="1.0.0")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://127.0.0.1:3000", "http://127.0.0.1:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Exception Handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f"HTTP exception caught: {exc}", exc_info=True)
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception caught: {exc}", exc_info=True)
    logger.error(traceback.format_exc())
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )

@app.on_event("startup")
def startup():
    """Initialize the database and validate configuration on startup."""
    try:
        # Validate OpenAI API key
        openai_api_key = os.getenv("OPENAI_API_KEY")
        if not openai_api_key:
            logger.warning("WARNING: OPENAI_API_KEY environment variable not set!")
        elif not openai_api_key.startswith("sk-"):
            logger.warning("WARNING: Invalid OpenAI API key format. Key must start with 'sk-'")
        elif openai_api_key.startswith("AIzaSy"):
            logger.warning("WARNING: Google API key detected instead of OpenAI API key")
        else:
            logger.info("OpenAI API key validated successfully")
            
        create_db_and_tables()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize application: {e}")
        raise

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo App API"}

@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok", "message": "Backend is running"}

# Include routers
app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(todos_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)