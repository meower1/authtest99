from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate
from app.services import auth as auth_service
from app.services import user as user_service

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def read_user_me(
    current_user: User = Depends(auth_service.get_current_active_user),
):
    """Get current user information."""
    return current_user


@router.get("/me", response_model=UserResponse)
async def read_user_me(
    current_user: User = Depends(auth_service.get_current_active_user),
):
    """Get current user information."""
    return current_user


@router.get("/me", response_model=UserResponse)
async def read_user_me(
    current_user: User = Depends(auth_service.get_current_active_user),
):
    """Get current user information."""
    return current_user


@router.get("/me", response_model=UserResponse)
async def read_user_me(
    current_user: User = Depends(auth_service.get_current_active_user),
):
    """Get current user information."""
    return current_user


@router.put("/me", response_model=UserResponse)
async def update_user_me(
    user_in: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth_service.get_current_active_user),
):
    """Update current user information."""
    user = user_service.update_user(db=db, user=current_user, user_in=user_in)
    return user
