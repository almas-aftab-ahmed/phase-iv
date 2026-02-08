from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
import uuid


class UserBase(SQLModel):
    """
    Base model for User with shared attributes.
    """
    email: str = Field(unique=True, nullable=False, max_length=255)
    first_name: Optional[str] = Field(default=None, max_length=50)
    last_name: Optional[str] = Field(default=None, max_length=50)
    is_active: bool = Field(default=True)


class User(UserBase, table=True):
    """
    User model representing a registered user of the application.
    
    Attributes:
        id: Unique identifier for the user (UUID)
        email: User's email address for login (unique)
        hashed_password: BCrypt-hashed password
        first_name: User's first name (optional)
        last_name: User's last name (optional)
        is_active: Indicates if the user account is active
        created_at: Timestamp when the user was created
        updated_at: Timestamp when the user was last updated
    """
    __tablename__ = "users"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str = Field(nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class UserCreate(UserBase):
    """
    Model for creating a new user.
    
    Attributes:
        password: Plain text password (will be hashed on creation)
    """
    password: str


class UserUpdate(SQLModel):
    """
    Model for updating user information.
    
    Attributes:
        first_name: User's first name (optional)
        last_name: User's last name (optional)
        email: User's email address (optional)
    """
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None


class UserRead(UserBase):
    """
    Model for reading user information (without password).
    
    Attributes:
        id: Unique identifier for the user
        created_at: Timestamp when the user was created
        updated_at: Timestamp when the user was last updated
    """
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime