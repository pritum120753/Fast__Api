import pytest
from fastapi.testclient import TestClient

from app.main import api
from app.store import store


@pytest.fixture()
def client() -> TestClient:
    store.clear()
    return TestClient(api)


@pytest.fixture()
def ticket_data() -> dict:
    return {
        "id": 1,
        "flight_name": "Emirates EK202",
        "flight_date": "2025-10-15",
        "flight_time": "14:30:00",
        "destination": "Dubai",
    }
