from sqlalchemy import Column, Integer, String, text, CheckConstraint
from api.db.database import Base

# User model
class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint(
            "role IN ('ADMINISTRATOR', 'IT_SUPPORT', 'USER')",
            name="check_valid_user_role"  
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    
    # User profile picture
    profile_picture=Column(String(255), nullable=True)
    #User role
    role=Column(String(20), default="USER", server_default=text("'USER'"), nullable=False)
    
    