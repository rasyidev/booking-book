import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.core.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

import app.core.database as core_db
core_db.engine = engine
app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="module")
def user_token_headers(client):
    client.post("/api/v1/auth/register", json={"email": "user@test.com", "password": "password"})
    r = client.post("/api/v1/auth/login", data={"username": "user@test.com", "password": "password"})
    return {"Authorization": f"Bearer {r.json()['access_token']}"}

@pytest.fixture(scope="module")
def admin_token_headers(client):
    client.post("/api/v1/auth/register", json={"email": "admin@test.com", "password": "password"})
    r = client.post("/api/v1/auth/login", data={"username": "admin@test.com", "password": "password"})
    
    from app.models.user import User
    db = TestingSessionLocal()
    admin = db.query(User).filter(User.email == "admin@test.com").first()
    admin.role = "admin"
    db.commit()
    db.close()
    
    return {"Authorization": f"Bearer {r.json()['access_token']}"}
