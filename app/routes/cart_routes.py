from fastapi import APIRouter , HTTPException , Header , Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import schemas , models
from app.auth import verify_access_token


router = APIRouter(prefix="/cart")

def get_db():
    db = SessionLocal()
    try :
        yield db
    finally:
        db.close()
    
def get_current_user(authorization: str | None = Header(default=None)):
    if authorization is None:
        raise HTTPException(status_code=401 , detail="Token Expire")
    token = authorization.split(" ")[1]
    return verify_access_token(token)

@router.post("/add" , response_model=schemas.CartResponse)
def add_to_cart(cart : schemas.CartCreate , current_user = Depends(get_current_user) , db : Session = Depends(get_db)):
   # Get Customer 
    user = db.query(models.User).filter(models.User.email == current_user["email"]).first()
    
    if not user:
        raise HTTPException(status_code=404 , detail="User Not Found")
    
    # check product exists 
    product = db.query(models.Product).filter(models.Product.id == cart.product_id).first()
    
    if not product:
        raise HTTPException(status_code=404 , detail="Product Not Found")
    
    # Create Cart Item
    new_cart = models.CartItem(user_id = user.id , product_id = cart.product_id , quantity = cart.quantity   )
    
    db.add(new_cart)
    db.commit()
    db.refresh(new_cart)
    return new_cart

@router.get("/", response_model=list[schemas.CartResponse])
def view_cart(current_user = Depends(get_current_user), db : Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email== current_user["email"]).first()
    if not user:
        raise HTTPException(status_code=404 , detail="User Not Found ")
    cart_items = db.query(models.CartItem).filter(models.CartItem.user_id == user.id).all()
    
    return cart_items

@router.delete("/remove/{cart_id}")
def remove_cart_item(cart_id : int , current_user = Depends(get_current_user) , db:Session=Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == current_user["email"]).first()
    if not user:
        raise HTTPException(status_code=404 , detail= "User Not Found")
    
    cart_item = db.query(models.CartItem).filter(models.CartItem.id == cart_id).first()
    if not cart_item:
        raise HTTPException(status_code=404 , detail="Cart Item Not Found")
    
    if cart_item.user_id != user.id: # type: ignore
        raise HTTPException( status_code= 403 , detail="Not Allowed")
    
    db.delete(cart_item)
    db.commit()
    return {"message":"Cart Item Removed "}