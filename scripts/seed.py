import csv
import ast
import random
import sys
import os

# Add the project root to sys.path so we can import app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core import database
from app.models.book import Book

def clean_genres(genre_str):
    try:
        # e.g., "['Classics', 'Fiction']" -> "Classics, Fiction"
        genres = ast.literal_eval(genre_str)
        if isinstance(genres, list):
            return ", ".join(genres)
    except:
        pass
    return genre_str

def clean_num_ratings(num_str):
    if not num_str:
        return 0
    return int(num_str.replace(",", ""))

def seed_data():
    csv_file = os.path.join(os.path.dirname(__file__), "data", "goodreads_data.csv")
    
    # Ensure tables are created before seeding
    database.Base.metadata.create_all(bind=database.engine)
    db = database.SessionLocal()
    
    try:
        with open(csv_file, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            books_to_insert = []
            
            for index, row in enumerate(reader):
                # Using a randomly generated fake 13-digit ISBN based on loop index to ensure uniqueness
                isbn = f"978{str(index).zfill(10)}"
                
                title = row.get("Book", "")
                if not title:
                    continue
                    
                author = row.get("Author", "")
                description = row.get("Description", "")
                
                genres = clean_genres(row.get("Genres", ""))
                
                avg_rating = 0.0
                try:
                    avg_rating = float(row.get("Avg_Rating", 0.0))
                except ValueError:
                    pass
                    
                num_rating = 0
                try:
                    num_rating = clean_num_ratings(row.get("Num_Ratings", "0"))
                except ValueError:
                    pass
                
                stock = random.randint(1, 10) # Assign random stock between 1-10
                
                book = Book(
                    isbn=isbn,
                    title=title,
                    author=author,
                    description=description,
                    genres=genres,
                    avg_rating=avg_rating,
                    num_rating=num_rating,
                    stock=stock
                )
                books_to_insert.append(book)
                
                # Batch insert every 1000
                if len(books_to_insert) >= 1000:
                    db.add_all(books_to_insert)
                    db.commit()
                    print(f"Inserted {index + 1} books...")
                    books_to_insert = []
            
            # Insert remaining
            if books_to_insert:
                db.add_all(books_to_insert)
                db.commit()
                print(f"Inserted complete! Final total ~ {index + 1} books.")
                
    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("Starting database seeding process...")
    seed_data()
