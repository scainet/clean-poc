"""FastAPI application entrypoint."""

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.car.infrastructure.api import router as car_router
from app.shared.auth import authenticate_user
from app.shared.config import settings

app = FastAPI(title="Clean Architecture POC")

app.include_router(car_router)


@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()) -> dict:
    """OAuth2 compatible token login."""
    if not authenticate_user(form_data.username, form_data.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return {"access_token": settings.HARDCODED_USERNAME, "token_type": "bearer"}
