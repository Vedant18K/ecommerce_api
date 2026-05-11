from passlib.context import CryptContext
from jose import jwt , JWTError
from fastapi import HTTPException , status

from datetime import datetime , timedelta , UTC


pwd_context = CryptContext(schemes=["bcrypt"],deprecated = "auto")

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def hash_password(password : str):
    return pwd_context.hash(password)

def verify_password(plain_password , hashed_password):
    return pwd_context.verify(plain_password , hashed_password)

def create_access_token(data:dict):
    to_encode = data.copy()
    
    expire = datetime.now(UTC)+ timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY , algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token:str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        email = payload.get("sub")
        role = payload.get("role")
        
        if email is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="Invalid Token")
        
        return{"email":email, "role":role}
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Token")