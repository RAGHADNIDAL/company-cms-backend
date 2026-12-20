from fastapi import FastAPI
from sqlalchemy import text

from database import engine
from routers import admin, auth, content, messages, services, users
app = FastAPI(title="Company CMS API")

app.include_router(services.router)
app.include_router(content.router)
app.include_router(messages.router)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(admin.router)


@app.get("/")
def root():
    return {"message": "Company CMS API is running"}


@app.get("/db-check")
def db_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"database": "connected"}