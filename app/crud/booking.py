from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from app.models.booking import Booking
from app.schemas.booking import BookingCreate

def get_active_bookings_count_by_user(db: Session, user_id: str):
    return db.query(Booking).filter(
        Booking.user_id == user_id, 
        Booking.status == "active"
    ).count()

def create_booking(db: Session, user_id: str, booking_in: BookingCreate):
    due_date = datetime.now(timezone.utc) + timedelta(days=7)
    db_booking = Booking(
        user_id=user_id,
        book_isbn=booking_in.book_isbn,
        due_date=due_date,
        status="active"
    )
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

def get_bookings_by_user(db: Session, user_id: str, limit: int = 20, offset: int = 0):
    return db.query(Booking).filter(Booking.user_id == user_id).offset(offset).limit(limit).all()

def get_all_bookings(db: Session, limit: int = 20, offset: int = 0):
    return db.query(Booking).offset(offset).limit(limit).all()

def get_booking_by_id(db: Session, booking_id: str):
    return db.query(Booking).filter(Booking.id == booking_id).first()

def update_booking_status(db: Session, db_booking: Booking, status: str):
    db_booking.status = status
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking
