from fastapi import FastAPI
from .api.auth import router as auth_router
from .api.tasks import router as tasks_router
from .api.chat import router as chat_router  # Import the new chat router
from .config.settings import settings
from sqlmodel import SQLModel
from .database.database import engine
from contextlib import asynccontextmanager

# Import models to register them with SQLModel
from .models import user, task, conversation, message


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler to initialize the database.
    """
    # Create database tables
    SQLModel.metadata.create_all(engine)
    yield


# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan
)


# Include routers
app.include_router(auth_router)
app.include_router(tasks_router)
app.include_router(chat_router)


@app.get("/")
def read_root():
    """
    Root endpoint for the API.
    
    Returns:
        dict: Welcome message and API information
    """
    return {
        "message": "Welcome to the Todo App API",
        "version": settings.app_version,
        "documentation": "/docs"
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint.
    
    Returns:
        dict: Health status
    """
    return {"status": "healthy"}