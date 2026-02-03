"""
Tests for the main FastAPI application.
"""

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_read_root():
    """Test that the root endpoint returns a welcome message."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_health_check():
    """Test that the health endpoint returns healthy status."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_add_numbers():
    """Test that the add endpoint correctly sums two numbers."""
    response = client.get("/add/5/3")
    assert response.status_code == 200
    assert response.json() == {"result": 8}
