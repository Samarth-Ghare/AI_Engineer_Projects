
import pytest

from fastapi.testclient import TestClient
from app.main import app, repository


@pytest.fixture
def client():
    # Reset in-memory storage before each test
    repository.candidates.clear()

    with TestClient(app) as test_client:
        yield test_client

    repository.candidates.clear()


def sample_candidate():
    return {
        "candidate_id": "CAND001",
        "full_name": "Rahul Sharma",
        "email": "rahul@gmail.com",
        "skills": ["Python", "SQL"],
        "experience_years": 2.5
    }


def test_create_candidate(client):
    response = client.post(
        "/candidates",
        json=sample_candidate()
    )

    assert response.status_code == 201
    assert response.json()["candidate_id"] == "CAND001"


def test_get_all_candidates(client):
    client.post("/candidates", json=sample_candidate())

    response = client.get("/candidates")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_candidate_by_id(client):
    client.post("/candidates", json=sample_candidate())

    response = client.get("/candidates/CAND001")

    assert response.status_code == 200
    assert response.json()["full_name"] == "Rahul Sharma"


def test_duplicate_candidate(client):
    client.post("/candidates", json=sample_candidate())

    response = client.post(
        "/candidates",
        json=sample_candidate()
    )

    assert response.status_code == 409


def test_update_candidate(client):
    client.post("/candidates", json=sample_candidate())

    updated_data = {
        "full_name": "Rahul Sharma",
        "email": "rahul@gmail.com",
        "skills": ["Python", "FastAPI"],
        "experience_years": 3.0
    }

    response = client.put(
        "/candidates/CAND001",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["experience_years"] == 3.0


def test_delete_candidate(client):
    client.post("/candidates", json=sample_candidate())

    response = client.delete("/candidates/CAND001")

    assert response.status_code == 204

    get_response = client.get("/candidates/CAND001")

    assert get_response.status_code == 404


def test_candidate_not_found(client):
    response = client.get("/candidates/CAND999")

    assert response.status_code == 404
