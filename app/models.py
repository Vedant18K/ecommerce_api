from sqlalchemy import Column , Integer, String , Float , ForeignKey

from sqlalchemy.orm import relationship

from app.database import Base

class User(Base):
    __tablename__ = "users"
    id              = Column(Integer, primary_key=True,index=True)
    username        = Column(String , unique=True)
    email           = Column(String , unique=True)
    hashed_password = Column(String)
    role            = Column(String , default="customer")
    
    # Relationship Seller Product
    products = relationship("Product",back_populates="owner")
    
class Product(Base):
    __tablename__ = "products"
    id          = Column(Integer , primary_key=True , index=True)
    name        = Column(String)
    description = Column(String)
    price       = Column(Float)
    stock       = Column(Integer)
    owner_id    = Column(Integer , ForeignKey("users.id"))
    
    # Relationship
    owner = relationship("User", back_populates="products")
    
class CartItem(Base):
    __tablename__ = "cart_items"
    
    id = Column(Integer , primary_key=True , index= True)
    quantity = Column(Integer)
    user_id = Column(Integer , ForeignKey("users.id"))
    product_id = Column(Integer , ForeignKey("products.id"))