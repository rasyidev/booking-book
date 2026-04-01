from typing import List, Annotated
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.api.deps import SessionDep, CurrentAdmin, get_current_user_optional
from app.schemas.book import BookCreate, BookUpdate, BookResponse
from app.crud import book as crud_book
from app.models.user import User

router = APIRouter(prefix="/books", tags=["books"])

@router.get("", response_model=List[BookResponse])
def get_books(
    db: SessionDep,
    current_user: Annotated[User | None, Depends(get_current_user_optional)],
    search: str = None,
    title: str = None,
    author: str = None,
    genres: str = None,
    published_year: int = None,
    available: bool = False,
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    if current_user:
        # Advanced search
        return crud_book.get_books_advanced(
            db, title=title or search, author=author, genres=genres, 
            published_year=published_year, available=available, 
            limit=limit, offset=offset
        )
    else:
        # Public search
        return crud_book.get_books_public(
            db, search=search, limit=limit, offset=offset
        )

@router.post("", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book_in: BookCreate, db: SessionDep, current_user: CurrentAdmin):
    db_book = crud_book.get_book_by_isbn(db, isbn=book_in.isbn)
    if db_book:
        raise HTTPException(status_code=400, detail="Book with this ISBN already exists")
    return crud_book.create_book(db, book=book_in)

@router.put("/{isbn}", response_model=BookResponse)
def update_book(isbn: str, book_in: BookUpdate, db: SessionDep, current_user: CurrentAdmin):
    db_book = crud_book.get_book_by_isbn(db, isbn=isbn)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    return crud_book.update_book(db, db_book=db_book, book_in=book_in)

@router.delete("/{isbn}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(isbn: str, db: SessionDep, current_user: CurrentAdmin):
    db_book = crud_book.get_book_by_isbn(db, isbn=isbn)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    crud_book.delete_book(db, db_book=db_book)
