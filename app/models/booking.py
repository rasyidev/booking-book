import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy import Column, String, DateTime, ForeignKey, Uuid
from app.core.database import Base

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(Uuid(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    book_isbn = Column(String, ForeignKey("books.isbn"), nullable=False, index=True)
    booking_date = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    due_date = Column(DateTime(timezone=True), nullable=False)
    status = Column(String, default="active", nullable=False) # 'active' or 'returned'
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
