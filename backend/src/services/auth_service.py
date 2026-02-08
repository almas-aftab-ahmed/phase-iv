from sqlmodel import Session, select
from typing import Optional
from datetime import timedelta
from fastapi import HTTPException, status
from ..models.user import User, UserCreate
from ..utils.auth import get_password_hash, authenticate_user, create_access_token


class AuthService:
    """
    Service class for handling authentication-related operations.
    """
    
    @staticmethod
    def register_user(session: Session, user_create: UserCreate) -> User:
        """
        Register a new user.
        
        Args:
            session: Database session
            user_create: User creation data
            
        Returns:
            User: The newly created user
            
        Raises:
            HTTPException: If email already exists
        """
        # Check if user with this email already exists
        statement = select(User).where(User.email == user_create.email)
        existing_user = session.exec(statement).first()
        
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered"
            )
        
        # Create new user
        hashed_password = get_password_hash(user_create.password)
        db_user = User(
            email=user_create.email,
            first_name=user_create.first_name,
            last_name=user_create.last_name,
            hashed_password=hashed_password
        )
        
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
        
        return db_user
    
    @staticmethod
    def login_user(session: Session, email: str, password: str) -> tuple[User, str]:
        """
        Authenticate user and generate access token.
        
        Args:
            session: Database session
            email: User's email address
            password: User's password
            
        Returns:
            tuple[User, str]: The authenticated user and access token
            
        Raises:
            HTTPException: If credentials are invalid
        """
        user = authenticate_user(session, email, password)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Create access token
        access_token_expires = timedelta(minutes=30)  # Could be configurable
        access_token = create_access_token(
            data={"sub": user.email}, expires_delta=access_token_expires
        )
        
        return user, access_token
    
    @staticmethod
    def get_user_by_email(session: Session, email: str) -> Optional[User]:
        """
        Get a user by their email address.
        
        Args:
            session: Database session
            email: User's email address
            
        Returns:
            User: The user if found, None otherwise
        """
        statement = select(User).where(User.email == email)
        user = session.exec(statement).first()
        return user