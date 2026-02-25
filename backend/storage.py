"""
CSV-backed storage for the Expense Tracker.

All expenses are persisted in expenses.csv next to this file.
Columns: id, amount, category, description, date, created_at
"""

import csv
from datetime import date, datetime
from pathlib import Path
from typing import Optional

CSV_PATH = Path(__file__).parent / "expenses.csv"

FIELDNAMES = ["id", "amount", "category", "description", "date", "created_at"]


def _ensure_file() -> None:
    """Create the CSV file with headers if it does not exist."""
    if not CSV_PATH.exists():
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def _row_to_dict(row: dict) -> dict:
    """Convert a raw CSV row (all strings) to typed Python values."""
    return {
        "id": int(row["id"]),
        "amount": float(row["amount"]),
        "category": row["category"],
        "description": row["description"],
        "date": date.fromisoformat(row["date"]),
        "created_at": datetime.fromisoformat(row["created_at"]),
    }


def read_all() -> list[dict]:
    """Return all expenses from the CSV as a list of typed dicts."""
    _ensure_file()
    rows: list[dict] = []
    with open(CSV_PATH, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Skip rows with any missing required fields
            if any(row.get(field) is None for field in FIELDNAMES):
                continue
            try:
                rows.append(_row_to_dict(row))
            except (ValueError, TypeError):
                continue  # Skip malformed rows
    return rows


def write_all(expenses: list[dict]) -> None:
    """Overwrite the CSV file with the given list of expense dicts."""
    _ensure_file()
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for exp in expenses:
            writer.writerow(
                {
                    "id": exp["id"],
                    "amount": exp["amount"],
                    "category": exp["category"],
                    "description": exp["description"],
                    "date": (
                        exp["date"].isoformat()
                        if isinstance(exp["date"], date)
                        else exp["date"]
                    ),
                    "created_at": (
                        exp["created_at"].isoformat()
                        if isinstance(exp["created_at"], datetime)
                        else exp["created_at"]
                    ),
                }
            )


def next_id(expenses: list[dict]) -> int:
    """Return the next auto-increment ID."""
    if not expenses:
        return 1
    return max(exp["id"] for exp in expenses) + 1

