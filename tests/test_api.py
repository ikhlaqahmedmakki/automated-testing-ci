from fastapi.testclient import TestClient
from src.main import app, fake_db

client = TestClient(app)

def setup_function():
    fake_db.clear()
    import src.main
    src.main.counter = 0

def test_create_user():
    response = client.post("/users/", json={"name": "Alice", "email": "alice@example.com", "age": 30})
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"
    assert data["age"] == 30

def test_create_user_duplicate_email():
    client.post("/users/", json={"name": "Alice", "email": "alice@example.com", "age": 30})
    response = client.post("/users/", json={"name": "Alicia", "email": "alice@example.com", "age": 25})
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"

def test_get_users():
    client.post("/users/", json={"name": "Alice", "email": "alice@example.com", "age": 30})
    client.post("/users/", json={"name": "Bob", "email": "bob@example.com", "age": 25})
    response = client.get("/users/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

def test_get_user_by_id():
    client.post("/users/", json={"name": "Alice", "email": "alice@example.com", "age": 30})
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Alice"

def test_get_user_not_found():
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

def test_update_user():
    client.post("/users/", json={"name": "Alice", "email": "alice@example.com", "age": 30})
    response = client.put("/users/1", json={"name": "Alice Smith", "age": 31})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Alice Smith"
    assert data["age"] == 31
    assert data["email"] == "alice@example.com"

def test_update_user_not_found():
    response = client.put("/users/999", json={"name": "Nobody"})
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

def test_delete_user():
    client.post("/users/", json={"name": "Alice", "email": "alice@example.com", "age": 30})
    response = client.delete("/users/1")
    assert response.status_code == 204
    
    response_get = client.get("/users/1")
    assert response_get.status_code == 404

def test_delete_user_not_found():
    response = client.delete("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"
