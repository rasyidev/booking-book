from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core import database
from app.core.config import settings
from app.api.main import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database models (No Alembic migrations per user request)
    database.Base.metadata.create_all(bind=database.engine)
    yield

app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Welcome to the Book Catalog & Booking API"}
