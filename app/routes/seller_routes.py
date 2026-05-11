from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Header
)

from sqlalchemy.orm import Session

from app.database import SessionLocal

from app import (
    models,
    schemas
)

from app.auth import verify_access_token


router = APIRouter(
    prefix="/seller"
)


# -------------------------
# DATABASE
# -------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# -------------------------
# CURRENT USER
# -------------------------

def get_current_user(
    authorization: str | None = Header(default=None)
):

    if authorization is None:

        raise HTTPException(
            status_code=401,
            detail="Token Missing"
        )

    token = authorization.split(" ")[1]

    return verify_access_token(token)


# -------------------------
# CREATE PRODUCT
# -------------------------

@router.post(
    "/create-product",
    response_model=schemas.ProductResponse
)
def create_product(

    product: schemas.ProductCreate,

    current_user = Depends(
        get_current_user
    ),

    db: Session = Depends(get_db)
):
    print(current_user)
    # ROLE CHECK
    if current_user["role"] not in [
        "seller",
        "admin"
    ]:

        raise HTTPException(
            status_code=403,
            detail="Only seller or admin allowed"
        )

    # Get current seller/admin user
    seller = db.query(
        models.User
    ).filter(
        models.User.email == current_user["email"]
    ).first()

    if not seller:

        raise HTTPException(
            status_code=404,
            detail="Seller not found"
        )

    # Create product
    new_product = models.Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
        owner_id=seller.id
    )

    db.add(new_product)

    db.commit()

    db.refresh(new_product)

    return new_product