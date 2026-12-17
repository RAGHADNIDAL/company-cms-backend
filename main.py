from fastapi import FastAPI
from routers import auth, content, messages, services
app = FastAPI(title="Company CMS API")
app.include_router(services.router)
app.include_router(content.router)
app.include_router(messages.router)
app.include_router(auth.router)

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