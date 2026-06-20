from collections.abc import Generator

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


def build_test_client() -> TestClient:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override_get_db() -> Generator[Session, None, None]:
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app)


def test_todo_crud_flow():
    client = build_test_client()

    create_response = client.post("/todos", json={"title": "Learn FastAPI"})
    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"] == 1
    assert created["title"] == "Learn FastAPI"
    assert created["completed"] is False

    list_response = client.get("/todos")
    assert list_response.status_code == 200
    assert list_response.json() == [created]

    update_response = client.put(f"/todos/{created['id']}", json={"completed": True})
    assert update_response.status_code == 200
    assert update_response.json()["completed"] is True

    delete_response = client.delete(f"/todos/{created['id']}")
    assert delete_response.status_code == 204

    missing_response = client.get(f"/todos/{created['id']}")
    assert missing_response.status_code == 404

    app.dependency_overrides.clear()
