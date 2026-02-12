"""
Rule-based categorization logic for financial transactions.
"""
from typing import Dict, List

CATEGORY_KEYWORDS: Dict[str, List[str]] = {
    "dining": ["starbucks", "restaurant", "cafe", "mcdonald", "burger", "pizza", "chipotle", "dunkin"],
    "groceries": ["walmart", "grocery", "supermarket", "whole foods", "kroger", "aldi", "safeway", "costco"],
    "transportation": ["uber", "lyft", "taxi", "bus", "train", "metro", "shell", "exxon", "chevron", "bp"],
    "entertainment": ["netflix", "movie", "cinema", "theater", "spotify", "concert", "amc", "hulu", "disney"],
    "utilities": ["electric", "water", "gas", "utility", "comcast", "verizon", "at&t", "internet", "pg&e"],
}

DEFAULT_CATEGORY = "other"


def categorize_transaction(description: str) -> str:
    """
    Categorize a transaction based on its description using keyword matching.
    Returns one of the 6 categories.
    """
    desc = description.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        for kw in keywords:
            if kw in desc:
                return category
    return DEFAULT_CATEGORY
