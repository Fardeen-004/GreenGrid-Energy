import os
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "app")
)

from app import app


def test_application_health():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_facility_data():
    client = app.test_client()

    response = client.get("/api/facilities")

    assert response.status_code == 200

    facilities = response.json

    assert len(facilities) == 3

    assert facilities[0]["name"] == "Coimbatore Solar Park"
    assert facilities[0]["generation"] == 480

    assert facilities[1]["name"] == "Madurai Solar Park"
    assert facilities[1]["generation"] == 210

    assert facilities[2]["name"] == "Tirunelveli Solar Park"
    assert facilities[2]["generation"] == 0


def test_total_generation():
    client = app.test_client()

    response = client.get("/api/summary")

    assert response.status_code == 200
    assert response.json["total_generation"] == 690
    assert response.json["total_facilities"] == 3
    assert response.json["offline_facilities"] == 1


def test_application_failure(monkeypatch):
    client = app.test_client()

    monkeypatch.setenv("SIMULATE_FAILURE", "true")

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json["status"] == "unhealthy"