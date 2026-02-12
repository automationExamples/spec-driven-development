"""
Integration tests for Transaction Categorizer API.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app, storage
from uuid import UUID

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_storage():
    """
    Clear the in-memory storage before each test for isolation.
    """
    storage._transactions.clear()

TRANSACTION = {
    "description": "Starbucks coffee",
    "amount": 4.50,
    "date": "2023-12-01"
}

def test_create_transaction():
    """
    Test creating a transaction and auto-categorization.
    """
    response = client.post("/transactions", json=TRANSACTION)
    assert response.status_code == 201
    data = response.json()
    assert data["description"] == TRANSACTION["description"]
    assert data["amount"] == TRANSACTION["amount"]
    assert data["date"] == TRANSACTION["date"]
    assert data["category"] == "dining"
    assert "id" in data and UUID(data["id"])
    assert "created_at" in data

    # Save ID for later tests
    global transaction_id
    transaction_id = data["id"]

def test_get_transaction():
    """
    Test retrieving a transaction by ID.
    """
    test_create_transaction()  # Ensure transaction exists
    response = client.get(f"/transactions/{transaction_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == transaction_id

def test_list_transactions():
    """
    Test listing all transactions.
    """
    test_create_transaction()
    response = client.get("/transactions")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert any(tx["id"] == transaction_id for tx in data)

def test_filter_transactions_by_category():
    """
    Test filtering transactions by category.
    """
    test_create_transaction()
    response = client.get("/transactions?category=dining")
    assert response.status_code == 200
    data = response.json()
    assert all(tx["category"] == "dining" for tx in data)

def test_delete_transaction():
    """
    Test deleting a transaction by ID.
    """
    test_create_transaction()
    response = client.delete(f"/transactions/{transaction_id}")
    assert response.status_code == 204
    # Should not be found after deletion
    response = client.get(f"/transactions/{transaction_id}")
    assert response.status_code == 404

def test_summary():
    """
    Test summary endpoint for category totals.
    """
    # Add two transactions in different categories
    client.post("/transactions", json={"description": "Walmart groceries", "amount": 50, "date": "2023-12-02"})
    client.post("/transactions", json={"description": "Uber ride", "amount": 20, "date": "2023-12-03"})
    response = client.get("/transactions/summary")
    if response.status_code != 200:
        print("SUMMARY RESPONSE:", response.text)
    assert response.status_code == 200
    data = response.json()["summary"]
    assert data["groceries"] == 50
    assert data["transportation"] == 20

def test_invalid_inputs():
    """
    Test input validation for transaction creation and filtering.
    """
    # Empty description
    resp = client.post("/transactions", json={"description": " ", "amount": 10, "date": "2023-12-01"})
    assert resp.status_code == 422
    # Negative amount
    resp = client.post("/transactions", json={"description": "Test", "amount": -5, "date": "2023-12-01"})
    assert resp.status_code == 422
    # Invalid date
    resp = client.post("/transactions", json={"description": "Test", "amount": 10, "date": "2023-13-01"})
    assert resp.status_code == 422
    # Invalid category filter
    resp = client.get("/transactions?category=invalidcat")
    assert resp.status_code == 422
