from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate

def get_book_by_isbn(db: Session, isbn: str):
    return db.query(Book).filter(Book.isbn == isbn).first()

def get_books_public(db: Session, search: str = None, limit: int = 20, offset: int = 0):
    query = db.query(Book)
    if search:
        query = query.filter(or_(
            Book.title.ilike(f"%{search}%"),
            Book.author.ilike(f"%{search}%")
        ))
    return query.offset(offset).limit(limit).all()

def get_books_advanced(db: Session, title: str = None, author: str = None, genres: str = None, published_year: int = None, available: bool = False, limit: int = 20, offset: int = 0):
    query = db.query(Book)
    if title:
        query = query.filter(Book.title.ilike(f"%{title}%"))
    if author:
        query = query.filter(Book.author.ilike(f"%{author}%"))
    if genres:
        query = query.filter(Book.genres.ilike(f"%{genres}%"))
    if published_year:
        query = query.filter(Book.published_year == published_year)
    if available:
        query = query.filter(Book.stock > 0)
    
    return query.offset(offset).limit(limit).all()

def create_book(db: Session, book: BookCreate):
    db_book = Book(
        isbn=book.isbn,
        title=book.title,
        author=book.author,
        description=book.description,
        genres=book.genres,
        published_year=book.published_year,
        stock=book.stock,
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def update_book(db: Session, db_book: Book, book_in: BookUpdate):
    update_data = book_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_book, field, value)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, db_book: Book):
    db.delete(db_book)
    db.commit()
