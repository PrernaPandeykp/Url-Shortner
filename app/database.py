from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Change password if needed
DATABASE_URL = "postgresql://postgres:password@localhost:5432/url_shortener"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()