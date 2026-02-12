"""
FastAPI application for Transaction Categorizer API.
"""
from fastapi import FastAPI, HTTPException, Query, status
from typing import List, Optional
from uuid import UUID
from app.models import Transaction, TransactionCreate, CATEGORY_CHOICES
from app.categorizer import categorize_transaction
from app.storage import TransactionStorage

app = FastAPI(title="Transaction Categorizer API")
storage = TransactionStorage()

@app.post("/transactions", response_model=Transaction, status_code=status.HTTP_201_CREATED)
def create_transaction(tx: TransactionCreate):
    category = categorize_transaction(tx.description)
    transaction = Transaction(**tx.dict(), category=category)
    storage.add(transaction)
    return transaction

@app.get("/transactions", response_model=List[Transaction])
def list_transactions(category: Optional[str] = Query(None, description="Filter by category")):
    if category and category not in CATEGORY_CHOICES:
        raise HTTPException(status_code=422, detail=f"Invalid category: {category}")
    return storage.list(category)


@app.get("/transactions/summary")
def get_summary():
    return {"summary": storage.summary()}

@app.get("/transactions/{transaction_id}", response_model=Transaction)
def get_transaction(transaction_id: UUID):
    tx = storage.get(transaction_id)
    if not tx:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return tx

@app.delete("/transactions/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(transaction_id: UUID):
    deleted = storage.delete(transaction_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return None
