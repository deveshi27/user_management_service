from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from services.users import models
from core.common.utils import verify_password, create_access_token, create_refresh_token
from jose import jwt
from core.config import settings
from services.users.service import UserService

class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def authenticate_user(self, identifier: str, password: str):
        
        user = self.db.query(models.User).filter(models.User.email == identifier).first()
        
        if not user:
            user = self.db.query(models.User).filter(models.User.username == identifier).first()

        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials"
            )
        return user

    def login_user(self, email: str = None, username: str = None, password: str = None):
        identifier = email or username
        user = self.authenticate_user(identifier, password)

        access_token = create_access_token(user.id)
        refresh_token = create_refresh_token(user.id)

        return {
            "username": user.username,
            "access_token": access_token,
            "refresh_token": refresh_token
        }
    
    def signup_user(self, user_data):
        user_service = UserService(self.db)

        
        if user_service.get_user_by_email(user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email or username already exists"
            )

        user = user_service.create_user(user_data)
        return user
    
    def refresh_access_token(self, refresh_token: str):
        try:
            payload = jwt.decode(refresh_token, settings.REFRESH_SECRET_KEY, algorithms=[settings.ALGORITHM])
            user_id = payload.get("user_id")
            if not user_id:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid refresh token"
                )
        except jwt.ExpiredSignatureError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token expired"
            )
        except jwt.JWTError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )

        new_access_token = create_access_token(user_id)
        return {"access_token": new_access_token}
