from sqlalchemy import Column, Integer, String, DateTime, Boolean
from database.db_setup import Base  
from datetime import datetime

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(128), nullable=False)
    phone_number = Column(String(20), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    active = Column(Boolean, default=True)
    roles = Column(String(100), nullable=True)

    def __repr__(self):
        return f'<User {self.first_name} {self.last_name}>'