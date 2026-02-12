"""
In-memory storage for transactions.
"""
from typing import Dict, List, Optional
from uuid import UUID
from app.models import Transaction

class TransactionStorage:
    """
    Simple in-memory storage for transactions using a dict.
    """
    def __init__(self):
        self._transactions: Dict[UUID, Transaction] = {}

    def add(self, transaction: Transaction) -> None:
        self._transactions[transaction.id] = transaction

    def get(self, transaction_id: UUID) -> Optional[Transaction]:
        return self._transactions.get(transaction_id)

    def delete(self, transaction_id: UUID) -> bool:
        return self._transactions.pop(transaction_id, None) is not None

    def list(self, category: Optional[str] = None) -> List[Transaction]:
        txs = list(self._transactions.values())
        if category:
            txs = [t for t in txs if t.category == category]
        return sorted(txs, key=lambda t: t.date, reverse=True)

    def summary(self) -> Dict[str, float]:
        summary = {}
        for t in self._transactions.values():
            summary[t.category] = summary.get(t.category, 0.0) + t.amount
        return summary
