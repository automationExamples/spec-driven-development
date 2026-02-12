"""
Pydantic models for Transaction Categorizer API.
Defines schemas and validation for transaction data.
"""
from pydantic import BaseModel, Field, validator
from typing import Optional
from uuid import UUID, uuid4
from datetime import date, datetime

CATEGORY_CHOICES = [
    "dining",
    "groceries",
    "transportation",
    "entertainment",
    "utilities",
    "other"
]

class TransactionCreate(BaseModel):
    """
    Schema for creating a new transaction.
    """
    description: str = Field(..., min_length=1, max_length=500)
    amount: float = Field(..., gt=0)
    date: date

    @validator("description")
    def description_not_blank(cls, v):
        if not v or not v.strip():
            raise ValueError("Description must not be empty or whitespace.")
        return v

class Transaction(TransactionCreate):
    """
    Schema for a transaction with ID, category, and timestamp.
    """
    id: UUID = Field(default_factory=uuid4)
    category: str = Field(..., description="Transaction category")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    @validator("category")
    def valid_category(cls, v):
        if v not in CATEGORY_CHOICES:
            raise ValueError(f"Category must be one of: {', '.join(CATEGORY_CHOICES)}")
        return v
