from sqlmodel import create_engine
from sqlalchemy.engine import Engine
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create the database engine
engine: Engine = create_engine(DATABASE_URL, echo=True)


def get_engine() -> Engine:
    """
    Returns the database engine instance.
    
    Returns:
        Engine: The SQLAlchemy engine connected to the database
    """
    return engine