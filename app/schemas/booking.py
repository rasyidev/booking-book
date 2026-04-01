from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import Literal

class BookingCreate(BaseModel):
    book_isbn: str

class BookingResponse(BaseModel):
    id: UUID
    user_id: UUID
    book_isbn: str
    booking_date: datetime
    due_date: datetime
    status: Literal["active", "returned"]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class BookingUpdate(BaseModel):
    status: Literal["active", "returned"]
