
# test_main.py - Testes unitários para Customer Service
from fastapi.testclient import TestClient
from .main import app

client = TestClient(app)

def test_create_customer():
	response = client.post("/customers", json={"name": "João", "email": "joao@example.com"})
	assert response.status_code == 200 or response.status_code == 201
	data = response.json()
	assert data["name"] == "João"
	assert data["email"] == "joao@example.com"
