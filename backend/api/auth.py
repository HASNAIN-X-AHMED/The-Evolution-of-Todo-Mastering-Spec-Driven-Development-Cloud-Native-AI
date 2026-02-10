import logging
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select
from database import get_session_dep
from models.domain import User
from auth import get_password_hash, authenticate_user, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES
from pydantic import BaseModel, EmailStr
from datetime import timedelta

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/auth", tags=["auth"])

class UserRegistration(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

@router.post("/signup")
async def signup(user_data: UserRegistration, session: Session = Depends(get_session_dep)):
    try:
        # Check if user already exists
        existing_user = session.exec(select(User).where(User.email == user_data.email)).first()
        if existing_user:
            return JSONResponse(
                status_code=400,
                content={"detail": "Email already registered"}
            )

        # Create new user
        hashed_password = get_password_hash(user_data.password)
        new_user = User(email=user_data.email, password_hash=hashed_password)
        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        # Generate token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": new_user.email}, expires_delta=access_token_expires
        )
        return {"access_token": access_token, "token_type": "bearer"}
    except Exception as e:
        logger.error(f"Signup error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error during signup"}
        )

@router.post("/signin")
async def signin(login_data: UserLogin, session: Session = Depends(get_session_dep)):
    try:
        user = authenticate_user(session, login_data.username, login_data.password)
        if not user:
            return JSONResponse(
                status_code=401,
                content={"detail": "Invalid email or password"}
            )

        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.email}, expires_delta=access_token_expires
        )
        return {"access_token": access_token, "token_type": "bearer"}
    except Exception as e:
        logger.error(f"Signin error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error during signin"}
        )