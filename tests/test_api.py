import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from api.main import app
from core.db import Base, get_session

engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

def override_get_session():
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()

app.dependency_overrides[get_session] = override_get_session
client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)

def test_get_empty_kb():
    response = client.get("/api/kb/")
    assert response.status_code == 200
    assert response.json() == []

def test_create_kb_entry():
    response = client.post(
        "/api/kb/",
        json={"question": "Тестовый вопрос?", "answer": "Тестовый ответ."}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["question"] == "Тестовый вопрос?"
    assert "id" in data

def test_delete_kb_entry():
    create_response = client.post(
        "/api/kb/",
        json={"question": "Удалить меня", "answer": "Пока"}
    )
    entry_id = create_response.json()["id"]
    delete_response = client.delete(f"/api/kb/{entry_id}")
    assert delete_response.status_code == 200
    assert client.get("/api/kb/").json() == []