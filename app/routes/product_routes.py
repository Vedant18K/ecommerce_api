from fastapi import APIRouter , Depends , HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models , schemas

router = APIRouter(prefix="/products")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
# get all product
@router.get("/",response_model=list[schemas.ProductResponse])
def get_product(db:Session= Depends(get_db)):
    products = db.query(models.Product).all()
    
    return products

@router.get("/{product_id}",response_model=schemas.ProductResponse)
def get_single_product(product_id = int , db:Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id==product_id).first()
    if not product:
        raise HTTPException(status_code=404,detail="Product Not Found")
    
    return product