from sqlalchemy import Column, Integer, String, Boolean
from core.connections.database import db  

class User(db.Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    is_active = Column(Boolean, default=True)
    hashed_password = Column(String, nullable=False)
