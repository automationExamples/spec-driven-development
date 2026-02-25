const API = "http://localhost:8000";

export interface Expense {
  id: number;
  amount: number;
  category: string;
  description: string;
  date: string;
}

export interface ExpensePayload {
  amount: number;
  category: string;
  description?: string;
  date?: string;
}

export async function clearAllExpenses(): Promise<void> {
  const res = await fetch(`${API}/expenses`);
  const expenses: Expense[] = await res.json();
  // Delete sequentially to avoid race conditions on the CSV file
  for (const e of expenses) {
    await fetch(`${API}/expenses/${e.id}`, { method: "DELETE" });
  }
  // Verify all expenses are gone
  const check = await fetch(`${API}/expenses`);
  const remaining: Expense[] = await check.json();
  if (remaining.length > 0) {
    // Retry once if any remain
    for (const e of remaining) {
      await fetch(`${API}/expenses/${e.id}`, { method: "DELETE" });
    }
  }
}

export async function createExpense(payload: ExpensePayload): Promise<Expense> {
  const res = await fetch(`${API}/expenses`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return res.json();
}

export async function getExpenses(): Promise<Expense[]> {
  const res = await fetch(`${API}/expenses`);
  return res.json();
}

export const today = new Date().toISOString().split("T")[0];

