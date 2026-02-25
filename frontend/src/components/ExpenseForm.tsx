import { useState, useEffect } from "react";
import { Expense, ExpensePayload, Category, CATEGORIES } from "../api";

interface Props {
  onSubmit: (payload: ExpensePayload) => Promise<void>;
  onCancel?: () => void;
  initial?: Expense;
}

const CATEGORY_LABELS: Record<Category, string> = {
  food: "Food",
  transport: "Transport",
  entertainment: "Entertainment",
  shopping: "Shopping",
  health: "Health",
  bills: "Bills",
  other: "Other",
};

export default function ExpenseForm({ onSubmit, onCancel, initial }: Props) {
  const [amount, setAmount] = useState(initial ? String(initial.amount) : "");
  const [category, setCategory] = useState<Category>(initial?.category ?? "food");
  const [description, setDescription] = useState(initial?.description ?? "");
  const [date, setDate] = useState(initial?.date ?? new Date().toISOString().split("T")[0]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (initial) {
      setAmount(String(initial.amount));
      setCategory(initial.category);
      setDescription(initial.description ?? "");
      setDate(initial.date);
    }
  }, [initial]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    const parsed = parseFloat(amount);
    if (!amount || isNaN(parsed) || parsed <= 0) {
      setError("Amount must be a positive number.");
      return;
    }
    if (!/^\d+(\.\d{1,2})?$/.test(amount)) {
      setError("Amount can have at most 2 decimal places.");
      return;
    }
    setLoading(true);
    try {
      await onSubmit({ amount: parsed, category, description, date });
      if (!initial) {
        setAmount("");
        setDescription("");
        setDate(new Date().toISOString().split("T")[0]);
        setCategory("food");
      }
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : "Something went wrong.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form className="expense-form" onSubmit={handleSubmit} data-testid="expense-form">
      {error && <p className="form-error" role="alert">{error}</p>}
      <div className="form-row">
        <input
          type="number"
          placeholder="Amount ($)"
          value={amount}
          onChange={(e) => {
            const val = e.target.value;
            // Allow empty, whole numbers, or decimals with at most 2 places
            if (val === "" || /^\d*\.?\d{0,2}$/.test(val)) {
              setAmount(val);
            }
          }}
          step="0.01"
          data-testid="input-amount"
        />
        <select
          value={category}
          onChange={(e) => setCategory(e.target.value as Category)}
          data-testid="input-category"
        >
          {CATEGORIES.map((c) => (
            <option key={c} value={c}>{CATEGORY_LABELS[c]}</option>
          ))}
        </select>
        <input
          type="date"
          value={date}
          onChange={(e) => setDate(e.target.value)}
          data-testid="input-date"
        />
      </div>
      <div className="form-row">
        <input
          type="text"
          placeholder="Description (optional)"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          data-testid="input-description"
          className="input-full"
        />
        <button type="submit" disabled={loading} data-testid="btn-submit">
          {loading ? "Saving…" : initial ? "Update" : "Add Expense"}
        </button>
        {onCancel && (
          <button type="button" onClick={onCancel} className="btn-secondary" data-testid="btn-cancel">
            Cancel
          </button>
        )}
      </div>
    </form>
  );
}

