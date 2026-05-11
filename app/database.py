from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

DATABSE_URL = "sqlite:///./ecommerce.db"

engine = create_engine(DATABSE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()