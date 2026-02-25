from datetime import date as Date, datetime
from typing import Optional
from pydantic import BaseModel, field_validator
from enum import Enum


class Category(str, Enum):
    food = "food"
    transport = "transport"
    entertainment = "entertainment"
    shopping = "shopping"
    health = "health"
    bills = "bills"
    other = "other"


class ExpenseCreate(BaseModel):
    amount: float
    category: Category
    description: Optional[str] = ""
    date: Optional[Date] = None

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("Amount must be greater than zero")
        return round(v, 2)

    @field_validator("description")
    @classmethod
    def description_max_length(cls, v: Optional[str]) -> Optional[str]:
        if v and len(v) > 500:
            raise ValueError("Description must be 500 characters or fewer")
        return v


class ExpenseUpdate(BaseModel):
    amount: Optional[float] = None
    category: Optional[Category] = None
    description: Optional[str] = None
    date: Optional[Date] = None

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: Optional[float]) -> Optional[float]:
        if v is not None and v <= 0:
            raise ValueError("Amount must be greater than zero")
        if v is not None:
            return round(v, 2)
        return v


class ExpenseResponse(BaseModel):
    id: int
    amount: float
    category: str
    description: Optional[str]
    date: Date
    created_at: datetime

    model_config = {"from_attributes": True}


class SummaryResponse(BaseModel):
    total: float
    by_category: dict[str, float]

