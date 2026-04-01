from fastapi import APIRouter
from app.api.routes import auth, books, bookings

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(books.router)
api_router.include_router(bookings.router)
