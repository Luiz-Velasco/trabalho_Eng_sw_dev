
# test_main.py - Testes unitários para Opportunity Service
from fastapi.testclient import TestClient
from .main import app

client = TestClient(app)

def test_create_opportunity():
	response = client.post("/opportunities", json={
		"title": "Venda X",
		"value": 1000.0,
		"status": "aberta",
		"customer_id": 1
	})
	assert response.status_code == 200 or response.status_code == 201
	data = response.json()
	assert data["title"] == "Venda X"
	assert data["value"] == 1000.0
	assert data["status"] == "aberta"
	assert data["customer_id"] == 1
