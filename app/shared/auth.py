"""OAuth2 authentication with hardcoded credentials."""

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from app.shared.config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


def authenticate_user(username: str, password: str) -> bool:
    """Validate credentials against hardcoded values."""
    return username == settings.HARDCODED_USERNAME and password == settings.HARDCODED_PASSWORD


def get_current_user(token: str = Depends(oauth2_scheme)) -> str:
    """Validate token and return the current username."""
    # In this simplified version the token itself is the username
    if token != settings.HARDCODED_USERNAME:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token

