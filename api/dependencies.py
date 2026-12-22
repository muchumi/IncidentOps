from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from api.db.database import get_db
from api.models.user import User
from api.models.revokedToken import RevokedToken
from api.auth import SECRET_KEY, ALGORITHM

#This code receives, verifies and uses that JWT to identify the currently authenticated user
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db))->User:
    # Exception raised when credentials cannot be validated
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )
    try:
        # Decode JWT token to retrieve the payload
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # Extract user's email and unique token identifier
        
        email=payload.get("sub")
        token_id=payload.get("jti")
        
        # validating if the required claims exists
        if email is None or token_id is None:
            raise credentials_exception
        
        if not isinstance(email, str) or not email.strip():
            raise credentials_exception
        
        if not isinstance(token_id, str) or not token_id.strip():
            raise credentials_exception
        email=email.strip().lower()
    except JWTError:
        raise credentials_exception
    
    # Checking whether the JWT has been revoked
    revoked_token=db.query(RevokedToken).filter(RevokedToken.jti==token_id).first()
    if revoked_token:
        raise credentials_exception 
    # querying the database to get the user with the email from the token
    user = db.query(User).filter(User.email==email).first()
    if user is None:
        raise credentials_exception
    return user  

# Role-Based Access Control (RBAC)
def require_roles(*allowed_roles: str):

    def role_checker(
        current_user: User = Depends(get_current_user)
    ) -> User:

        user_role = (current_user.role or "").strip().upper()
        roles = {role.strip().upper() for role in allowed_roles}
        if user_role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to access this resource."
            )

        return current_user

    return role_checker


# Individual role dependencies
require_admin = require_roles("ADMINISTRATOR")

require_it_support = require_roles("IT_SUPPORT")

require_admin_or_it_support = require_roles(
    "ADMINISTRATOR",
    "IT_SUPPORT"
)
