from typing import List
from fastapi import APIRouter, HTTPException, status, Query
from app.api.deps import SessionDep, CurrentUser, CurrentAdmin
from app.schemas.booking import BookingCreate, BookingResponse, BookingUpdate
from app.crud import booking as crud_booking
from app.crud import book as crud_book

router = APIRouter(prefix="/bookings", tags=["bookings"])

@router.post("", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def create_booking(booking_in: BookingCreate, db: SessionDep, current_user: CurrentUser):
    # 1. Check active bookings < 3
    active_count = crud_booking.get_active_bookings_count_by_user(db, user_id=current_user.id)
    if active_count >= 3:
        raise HTTPException(status_code=400, detail="Cannot exceed 3 active bookings.")

    # 2. Check book stock > 0
    book = crud_book.get_book_by_isbn(db, isbn=booking_in.book_isbn)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found.")
    if book.stock <= 0:
        raise HTTPException(status_code=400, detail="Book is out of stock.")
    
    # 3. Decrement stock & Create booking
    book.stock -= 1
    db.add(book)
    # The transaction commit is handled inside create_booking but since we modified 
    # the book here, we should ideally commit together. Let's do it in the route to be safe.
    
    new_booking = crud_booking.create_booking(db, user_id=current_user.id, booking_in=booking_in)
    return new_booking

@router.get("/me", response_model=List[BookingResponse])
def get_my_bookings(
    db: SessionDep, 
    current_user: CurrentUser,
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    return crud_booking.get_bookings_by_user(db, user_id=current_user.id, limit=limit, offset=offset)

@router.get("", response_model=List[BookingResponse])
def get_all_bookings(
    db: SessionDep, 
    current_user: CurrentAdmin,
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    return crud_booking.get_all_bookings(db, limit=limit, offset=offset)

@router.put("/{booking_id}", response_model=BookingResponse)
def update_booking(booking_id: str, booking_in: BookingUpdate, db: SessionDep, current_user: CurrentAdmin):
    db_booking = crud_booking.get_booking_by_id(db, booking_id=booking_id)
    if not db_booking:
        raise HTTPException(status_code=404, detail="Booking not found.")
    
    if db_booking.status == "active" and booking_in.status == "returned":
        # Return book and increment stock
        book = crud_book.get_book_by_isbn(db, isbn=db_booking.book_isbn)
        if book:
            book.stock += 1
            db.add(book)
    
    updated_booking = crud_booking.update_booking_status(db, db_booking=db_booking, status=booking_in.status)
    return updated_booking
