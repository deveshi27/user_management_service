from fastapi import FastAPI
from api.user.v1 import router as user_router 
from api.auth.v1 import router as auth_router 
app = FastAPI()

app.include_router(user_router,prefix="/api/v1")

app.include_router(auth_router,prefix="/api/v1")