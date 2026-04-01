# Book Catalog & Booking API

A FastAPI backend for a Book Catalog system with a built-in booking engine.

## Tech Stack
- **Framework:** FastAPI
- **Database:** PostgreSQL (with SQLAlchemy ORM)
- **Package Manager:** `uv`
- **Authentication:** JWT (JSON Web Tokens)
- **Validation:** Pydantic

## Features
- **Public Users:** Basic search for books (Title, Author).
- **Authenticated Users:** Advanced filtering (Genres, Year, Availability) and the ability to book up to 3 books for a maximum 7-day period.
- **Admin:** Full CRUD operations on books and manual updating of booking statuses to return books (which recursively auto-increments stock).

## Setup & Running

1. **Install Dependencies**
Ensure you have [uv](https://github.com/astral-sh/uv) installed, then sync the dependencies:
```bash
uv sync
```
*Alternatively, you can use pip to install the dependencies:*
```bash
pip install -r requirements.txt
```

2. **Start the Database**
Spin up the local PostgreSQL database using Docker Compose:
```bash
docker compose up -d
```

3. **Start the Development Server**
Run the FastAPI application with Uvicorn:
```bash
uv run uvicorn app.main:app --reload
```
The interactive API documentation (Swagger UI) will be widely available at `http://localhost:8000/docs`.

4. **Seed the Database (Optional)**
If you want to populate your database with real dataset from Goodreads, wait until the database is fully up and running, then execute the seed script:
```bash
uv run python scripts/seed.py
```

## Testing

The testing suite utilizes `pytest` with an isolated mock SQLite in-memory database to ensure it doesn't affect your PostgreSQL data.

To run the full suite of integration tests, use:
```bash
uv run pytest tests/
```
