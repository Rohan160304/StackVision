from fastapi import FastAPI
from sqlalchemy import text

from app.database.base import Base
from app.database.database import engine
from app.api.v1.auth import router as auth_router
from app.core.dependencies import get_current_user
from fastapi import FastAPI, Depends
from app.api.v1.repository import router as repository_router
from app.api.v1.github import router as github_router
from app.api.v1.detector import router as detector_router

# Import all models so SQLAlchemy knows about them
import app.models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="StackVision API",
    description="Analyze GitHub repositories and detect their technology stack.",
    version="1.0.0",
)
app.include_router(auth_router)
app.include_router(repository_router)
app.include_router(github_router)
app.include_router(detector_router)

@app.get("/")
def root():
    return {"message": "Welcome to StackVision API 🚀"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/db-test")
def database_test():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"database": "Connected successfully ✅"}

@app.get("/profile")
def profile(current_user=Depends(get_current_user)):
    return {
        "message": "You are authenticated!",
        "user": current_user
    }