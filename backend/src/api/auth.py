from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session
from typing import Dict
from ..database.database import get_engine
from ..models.user import UserCreate, UserRead
from ..services.auth_service import AuthService
from ..utils.auth import get_current_user_from_token
from jose import JWTError


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register(user_create: UserCreate):
    """
    Register a new user.
    
    Args:
        user_create: User creation data
        
    Returns:
        UserRead: The created user information (without password)
    """
    # Get database session
    engine = get_engine()
    with Session(engine) as session:
        return AuthService.register_user(session, user_create)


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Authenticate user and return access token.
    
    Args:
        form_data: Login form data containing username (email) and password
        
    Returns:
        Dict: Access token and token type
    """
    # Get database session
    engine = get_engine()
    with Session(engine) as session:
        user, access_token = AuthService.login_user(
            session, form_data.username, form_data.password
        )
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": UserRead.from_orm(user)
        }


@router.get("/me", response_model=UserRead)
def read_users_me(current_user: UserRead = Depends(get_current_user_from_token)):
    """
    Get current user information.
    
    Args:
        current_user: The authenticated user (extracted from token)
        
    Returns:
        UserRead: The current user's information
    """
    return current_user