
from fastapi.testclient import TestClient

from app.main import app
from app.core.database import get_db


class FakeDatabase:
    def execute(self, query):
        return 1

    def close(self):
        pass


def override_get_db():
    db = FakeDatabase()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_database_health():
    response = client.get("/health/database")

    assert response.status_code == 200
    assert response.json()["database"] == "connected"
