from fastapi import APIRouter , Depends , HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models , schemas
from app.auth import hash_password , verify_password , create_access_token

router = APIRouter(prefix="/auth")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
    
# signup APi 
@router.post("/signup", response_model=schemas.UserResponse)
def signup(user:schemas.UserSignup, db : Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user : 
        raise HTTPException(status_code=400 , detail="Email Already Exists")
    
    new_user = models.User(username = user.username , email = user.email , hashed_password = hash_password(user.password) , role = "customer")
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.post("/login")
def login(user:schemas.UserLogin , db : Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    
    if not db_user:
        raise HTTPException(status_code=400 , detail= " Invalid Credential " )
    
    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=400 , detail="Invalid Credential")
    
    access_token = create_access_token(data={"sub":db_user.email , "role":db_user.role})
    
    return {
        "access_token":access_token,
        "token_type":"bearer"
    }