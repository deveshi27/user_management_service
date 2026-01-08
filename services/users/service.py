from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from services.users import models, schemas
from core.common.utils import hash_password  

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def create_user(self, user_data: schemas.UserCreate) -> models.User:
        if self.get_user_by_email(user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        db_user = models.User(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hash_password(user_data.password),
            is_active=user_data.is_active,
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def get_all_users(self):
        return self.db.query(models.User).all()

    def get_user_by_id(self, user_id: int):
        db_user = self.db.query(models.User).filter(models.User.id == user_id).first()
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return db_user

    def get_user_by_email(self, email: str):
        return self.db.query(models.User).filter(models.User.email == email).first()

    def update_user(self, user_id: int, user_data: schemas.UserUpdate):
        db_user = self.get_user_by_id(user_id)  
        for field, value in user_data.model_dump(exclude_unset=True).items():
            if field == "password":
                setattr(db_user, "hashed_password", hash_password(value))
            else:
                setattr(db_user, field, value)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def delete_user(self, user_id: int):
        db_user = self.db.query(models.User).filter(models.User.id == user_id).first()
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        self.db.delete(db_user)
        self.db.commit()
        return {"detail": f"User with id {user_id} deleted successfully"}

