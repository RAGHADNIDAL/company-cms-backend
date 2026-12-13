import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Read the secrets from the .env file
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# The connection to PostgreSQL
engine = create_engine(DATABASE_URL)

# A factory that makes a new session (conversation) with the database
SessionLocal = sessionmaker(bind=engine)


# All our tables will inherit from this class
class Base(DeclarativeBase):
    pass


# Gives each request its own session, and closes it when the request ends
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()