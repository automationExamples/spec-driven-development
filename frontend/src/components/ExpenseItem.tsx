import { useState } from "react";
import { Expense, ExpensePayload } from "../api";
import ExpenseForm from "./ExpenseForm";

interface Props {
  expense: Expense;
  onUpdate: (id: number, payload: Partial<ExpensePayload>) => Promise<void>;
  onDelete: (id: number) => Promise<void>;
}

const CATEGORY_EMOJI: Record<string, string> = {
  food: "🍔",
  transport: "🚗",
  entertainment: "🎬",
  shopping: "🛍️",
  health: "💊",
  bills: "🧾",
  other: "📦",
};

export default function ExpenseItem({ expense, onUpdate, onDelete }: Props) {
  const [editing, setEditing] = useState(false);
  const [deleting, setDeleting] = useState(false);

  const handleUpdate = async (payload: ExpensePayload) => {
    await onUpdate(expense.id, payload);
    setEditing(false);
  };

  const handleDelete = async () => {
    setDeleting(true);
    try {
      await onDelete(expense.id);
    } finally {
      setDeleting(false);
    }
  };

  if (editing) {
    return (
      <li className="expense-item editing">
        <ExpenseForm
          initial={expense}
          onSubmit={handleUpdate}
          onCancel={() => setEditing(false)}
        />
      </li>
    );
  }

  return (
    <li className="expense-item" data-testid="expense-item">
      <div className="expense-left">
        <span className="category-badge" data-testid="category-badge">
          {CATEGORY_EMOJI[expense.category]} {expense.category}
        </span>
        <span className="expense-description" data-testid="expense-description">
          {expense.description || <em>No description</em>}
        </span>
        <span className="expense-date" data-testid="expense-date">{expense.date}</span>
      </div>
      <div className="expense-right">
        <strong className="expense-amount" data-testid="expense-amount">
          ${expense.amount.toFixed(2)}
        </strong>
        <button
          className="btn-icon"
          onClick={() => setEditing(true)}
          data-testid="btn-edit"
          title="Edit"
        >
          ✏️
        </button>
        <button
          className="btn-icon btn-danger"
          onClick={handleDelete}
          disabled={deleting}
          data-testid="btn-delete"
          title="Delete"
        >
          🗑️
        </button>
      </div>
    </li>
  );
}

