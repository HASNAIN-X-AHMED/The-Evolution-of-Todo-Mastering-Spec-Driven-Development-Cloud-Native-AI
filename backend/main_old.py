from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from . import db as db_module  # Import the module using relative import
from .api.todos import router as todos_router
from .api.auth import router as auth_router
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Evolution of Todo API", version="0.1.0")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Exception Handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception caught: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc) or "Internal Server Error"},
    )

@app.on_event("startup")
def startup():
    """Initialize the database on startup."""
    try:
        db_module.init_db()
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")

@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok", "message": "Backend is running"}

# Include routers
app.include_router(auth_router)
app.include_router(todos_router)