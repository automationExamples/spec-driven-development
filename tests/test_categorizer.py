"""
Unit tests for categorization logic.
"""
import pytest
from app.categorizer import categorize_transaction

@pytest.mark.parametrize("description,expected", [
    ("Starbucks coffee", "dining"),
    ("Walmart Supercenter", "groceries"),
    ("Uber ride downtown", "transportation"),
    ("Netflix monthly subscription", "entertainment"),
    ("Comcast internet bill", "utilities"),
    ("Random purchase", "other"),
    ("  ", "other"),
    ("Movie at AMC", "entertainment"),
    ("Shell gas station", "transportation"),
    ("Whole Foods groceries", "groceries"),
    ("Burger King", "dining"),
    ("PG&E electric bill", "utilities"),
])
def test_categorize_transaction(description, expected):
    assert categorize_transaction(description) == expected
