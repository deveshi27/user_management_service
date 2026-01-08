from sqlalchemy.orm import sessionmaker
from core.connections.database import db


SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=db.engine)

def get_db():
    
    db_session = SessionLocal()
    try:
        yield db_session
    finally:
        db_session.close()
