from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class BookBase(BaseModel):
    title: str
    author: str
    description: Optional[str] = None
    genres: Optional[str] = None
    published_year: Optional[int] = None
    stock: int = 0

class BookCreate(BookBase):
    isbn: str

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    description: Optional[str] = None
    genres: Optional[str] = None
    published_year: Optional[int] = None
    stock: Optional[int] = None

class BookResponse(BookBase):
    isbn: str
    avg_rating: float
    num_rating: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
