from sqlalchemy import Column, Integer, String
from api.db.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    
    # User profile picture
    profile_picture=Column(String(255), nullable=True)
    #User role
    role=Column(String(20), default="USER", nullable=False)
    