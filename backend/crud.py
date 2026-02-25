from datetime import date, datetime
from typing import Optional

import storage
from schemas import ExpenseCreate, ExpenseUpdate


def get_expenses(
    category: Optional[str] = None,
    search: Optional[str] = None,
) -> list[dict]:
    expenses = storage.read_all()

    if category:
        expenses = [e for e in expenses if e["category"] == category]

    if search:
        term = search.lower()
        expenses = [
            e for e in expenses if term in (e["description"] or "").lower()
        ]

    # Newest first: sort by date desc, then created_at desc
    expenses.sort(key=lambda e: (e["date"], e["created_at"]), reverse=True)
    return expenses


def get_expense(expense_id: int) -> Optional[dict]:
    for exp in storage.read_all():
        if exp["id"] == expense_id:
            return exp
    return None


def create_expense(expense_in: ExpenseCreate) -> dict:
    expenses = storage.read_all()
    category_val = (
        expense_in.category.value
        if hasattr(expense_in.category, "value")
        else expense_in.category
    )
    new_expense = {
        "id": storage.next_id(expenses),
        "amount": expense_in.amount,
        "category": category_val,
        "description": expense_in.description or "",
        "date": expense_in.date or date.today(),
        "created_at": datetime.utcnow(),
    }
    expenses.append(new_expense)
    storage.write_all(expenses)
    return new_expense


def update_expense(expense_id: int, expense_in: ExpenseUpdate) -> Optional[dict]:
    expenses = storage.read_all()
    for i, exp in enumerate(expenses):
        if exp["id"] == expense_id:
            update_data = expense_in.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                if hasattr(value, "value"):   # unwrap Enum
                    value = value.value
                expenses[i][field] = value
            storage.write_all(expenses)
            return expenses[i]
    return None


def delete_expense(expense_id: int) -> bool:
    expenses = storage.read_all()
    filtered = [e for e in expenses if e["id"] != expense_id]
    if len(filtered) == len(expenses):
        return False
    storage.write_all(filtered)
    return True


def get_summary() -> dict:
    by_category: dict[str, float] = {}
    for exp in storage.read_all():
        by_category[exp["category"]] = round(
            by_category.get(exp["category"], 0.0) + exp["amount"], 2
        )
    total = round(sum(by_category.values()), 2)
    return {"total": total, "by_category": by_category}

