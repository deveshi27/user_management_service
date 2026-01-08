from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from core.config import settings

class Database:

    def __init__(self, database_url: str):
        self.engine = create_engine(database_url, echo=True)  
        self.Base = declarative_base()


db = Database(settings.DATABASE_URL)
