from pydantic import BaseModel, EmailStr, ConfigDict, field_validator
from typing import Optional, Literal

# Creating Pydantic models to validate request and response data

# Request body for creating a new user
class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str

# Response model for returning user data (does not include password for security reasons)
class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    profile_picture: Optional[str]=None
    role: Literal["ADMINISTRATOR", "IT_SUPPORT", "USER"]
    # required to return SQLAlchemy models inform of JSON response
    model_config = ConfigDict(from_attributes=True)
    
# Request schema for administrative role updates    
class UserRoleUpdate(BaseModel):
    role: Literal["ADMINISTRATOR", "IT_SUPPORT", "USER"]
    @field_validator("role", mode="before")
    @classmethod
    def normalize_role(cls, value):
        if isinstance(value, str):
            return value.strip().upper()
        return value