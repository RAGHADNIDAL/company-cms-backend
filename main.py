from fastapi import FastAPI

app = FastAPI(title="Company CMS API")


@app.get("/")
def root():
    return {"message": "Company CMS API is running"}
from sqlalchemy import text
from database import engine


@app.get("/db-check")
def db_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"database": "connected"}