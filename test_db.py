from backend.db import engine, init_db
from sqlmodel import Session
from sqlalchemy import text
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_connection():
    try:
        logger.info("Connecting to Neon DB...")
        init_db()
        logger.info("Tables initialized successfully.")

        with Session(engine) as session:
            # Simple query to test - using text() for raw SQL
            res = session.execute(text("SELECT 1"))
            logger.info(f"Query successful: {res.fetchone()}")

    except Exception as e:
        logger.error(f"DATABASE CONNECTION FAILED: {e}", exc_info=True)

if __name__ == "__main__":
    test_connection()
