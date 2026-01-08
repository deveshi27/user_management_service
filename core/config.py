class Settings:
    DATABASE_URL = "postgresql://postgres:deveshi1234@localhost:5432/user_management_db"
    SECRET_KEY = "U2PKeW12BNwJXYHgI1ny0Jgt8U2PN5Ba"
    REFRESH_SECRET_KEY = "BNwJXYHgt8U2PN5BaI1ny0Jg"
    ACCESS_TOKEN_EXPIRE_MINUTES = 20
    REFRESH_TOKEN_EXPIRE_DAYS = 1
    ALGORITHM = "HS256"

settings = Settings()


