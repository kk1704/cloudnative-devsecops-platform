from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "bad"}


def test_create_incident():
    r = client.post("/incidents", json={"title": "BGP down", "severity": "high"})
    assert r.status_code == 201
    assert r.json()["title"] == "BGP down"


def test_bad_severity():
    r = client.post("/incidents", json={"title": "x", "severity": "urgent"})
    assert r.status_code == 422


def test_metrics():
    assert client.get("/metrics").status_code == 200
