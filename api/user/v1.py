from fastapi import APIRouter,Depends , status
from sqlalchemy.orm import Session
from sqlalchemy import text 
from core.database.session import get_db
from services.users import service, schemas,models
from core.common.dependencies import get_current_user 

router = APIRouter(prefix="/users", tags=["Users"])

def get_user_service(db: Session = Depends(get_db)):
    return service.UserService(db)


@router.get("/health")
async def health_check():
    return {"status": "ok", "message": "User service is healthy"}

@router.post("/", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, user_service: service.UserService = Depends(get_user_service), current_user: models.User = Depends(get_current_user) ):
    return user_service.create_user(user)

@router.get("/", response_model=list[schemas.UserResponse])
def get_all_users(user_service: service.UserService = Depends(get_user_service),
    current_user: models.User = Depends(get_current_user)):
    return user_service.get_all_users()


@router.get("/{user_id}", response_model=schemas.UserResponse)
def get_user(user_id: int, user_service: service.UserService = Depends(get_user_service),
    current_user: models.User = Depends(get_current_user)):
    return user_service.get_user_by_id(user_id)


@router.put("/{user_id}", response_model=schemas.UserResponse)
def update_user(user_id: int, user_data: schemas.UserUpdate, user_service: service.UserService = Depends(get_user_service),
    current_user: models.User = Depends(get_current_user)):
    return user_service.update_user(user_id, user_data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, user_service: service.UserService = Depends(get_user_service),
    current_user: models.User = Depends(get_current_user)):
    return user_service.delete_user(user_id)
