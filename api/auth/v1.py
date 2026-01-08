from fastapi import APIRouter, Depends,status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from services.auth.jwt import service as auth_service
from services.auth.jwt import schemas
from core.database.session import get_db  
from services.users import service as user_service, schemas as user_schemas
router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=schemas.LoginResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    service = auth_service.AuthService(db)
    return service.login_user(
        username=form_data.username,
        password=form_data.password
    )

@router.post("/signup", response_model=user_schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def signup(user: user_schemas.UserCreate, db: Session = Depends(get_db)):
    service = auth_service.AuthService(db)
    return service.signup_user(user)

@router.post("/refresh-token", response_model=schemas.RefreshTokenResponse)
def refresh_token(request: schemas.RefreshTokenRequest, db: Session = Depends(get_db)):
    service = auth_service.AuthService(db)
    return service.refresh_access_token(request.refresh_token)
