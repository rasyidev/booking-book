import pytest

def test_admin_create_book(client, user_token_headers, admin_token_headers):
    # User tries to create book (should fail 403)
    book_data = {
        "isbn": "1234567890",
        "title": "Clean Code",
        "author": "Bob",
        "stock": 2
    }
    r = client.post("/api/v1/books", json=book_data, headers=user_token_headers)
    assert r.status_code == 403

    # Admin creates book
    r = client.post("/api/v1/books", json=book_data, headers=admin_token_headers)
    assert r.status_code == 201

def test_search_books(client, user_token_headers):
    # Public search
    r = client.get("/api/v1/books?search=Clean")
    assert r.status_code == 200
    assert len(r.json()) > 0
    
    # Advanced search with Auth
    r = client.get("/api/v1/books?author=Bob&available=true", headers=user_token_headers)
    assert r.status_code == 200
    assert len(r.json()) > 0

def test_booking_constraints(client, user_token_headers):
    # User books the book
    r = client.post("/api/v1/bookings", json={"book_isbn": "1234567890"}, headers=user_token_headers)
    assert r.status_code == 201
    
    # User books a second copy
    r = client.post("/api/v1/bookings", json={"book_isbn": "1234567890"}, headers=user_token_headers)
    assert r.status_code == 201

    # User tries to book out of stock book
    r = client.post("/api/v1/bookings", json={"book_isbn": "1234567890"}, headers=user_token_headers)
    assert r.status_code == 400
    assert "stock" in r.json()["detail"].lower()

    # Get my bookings
    r = client.get("/api/v1/bookings/me", headers=user_token_headers)
    assert r.status_code == 200
    assert len(r.json()) == 2
