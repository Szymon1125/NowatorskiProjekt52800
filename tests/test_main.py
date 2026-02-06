from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_read_item():
    response = client.post("/items/1", json={"name": "Test", "price": 10.5})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test"
    assert data["price"] == 10.5

    response = client.get("/items/1")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test"