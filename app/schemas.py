from pydantic import BaseModel ,EmailStr , ConfigDict

class UserSignup(BaseModel):
    username : str
    email : EmailStr
    password : str
    
class UserLogin(BaseModel):
    email : EmailStr
    password : str
    
class UserResponse(BaseModel):
    id : int
    username : str
    email : str
    role : str
    
    model_config = ConfigDict(from_attributes=True)
    
class ProductCreate(BaseModel):
    name : str
    description : str
    price : float
    stock : int
    
class ProductResponse(BaseModel):
    id : int
    name : str
    description : str
    price : float
    stock : int
    owner_id : int
    
    model_config = ConfigDict(from_attributes=True)
    
class CartCreate(BaseModel):
    product_id : int
    quantity   : int 

class CartResponse(BaseModel):
    id : int
    user_id : int
    product_id : int
    quantity : int
    
    model_config = ConfigDict(from_attributes=True)