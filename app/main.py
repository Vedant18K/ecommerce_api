from fastapi import FastAPI
from app.database import Base , engine
from app.routes import auth_routes , seller_routes , product_routes , cart_routes

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_routes.router)
app.include_router(seller_routes.router)
app.include_router(product_routes.router)
app.include_router(cart_routes.router)
