const BASE_URL = "http://localhost:8000";

export type Category =
  | "food"
  | "transport"
  | "entertainment"
  | "shopping"
  | "health"
  | "bills"
  | "other";

export const CATEGORIES: Category[] = [
  "food",
  "transport",
  "entertainment",
  "shopping",
  "health",
  "bills",
  "other",
];

export interface Expense {
  id: number;
  amount: number;
  category: Category;
  description: string;
  date: string;
  created_at: string;
}

export interface Summary {
  total: number;
  by_category: Partial<Record<Category, number>>;
}

export interface ExpensePayload {
  amount: number;
  category: Category;
  description?: string;
  date?: string;
}

async function request<T>(
  path: string,
  options?: RequestInit
): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (res.status === 204) return undefined as T;
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    let message: string;
    if (Array.isArray(err.detail)) {
      // FastAPI validation errors return detail as an array of objects
      message = err.detail.map((e: { msg: string }) => e.msg).join("; ");
    } else if (typeof err.detail === "string") {
      message = err.detail;
    } else {
      message = `Request failed: ${res.status}`;
    }
    throw new Error(message);
  }
  return res.json();
}

export const api = {
  getExpenses: (params?: { category?: string; search?: string }) => {
    const qs = new URLSearchParams();
    if (params?.category) qs.set("category", params.category);
    if (params?.search) qs.set("search", params.search);
    const query = qs.toString() ? `?${qs}` : "";
    return request<Expense[]>(`/expenses${query}`);
  },

  getSummary: () => request<Summary>("/expenses/summary"),

  createExpense: (payload: ExpensePayload) =>
    request<Expense>("/expenses", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  updateExpense: (id: number, payload: Partial<ExpensePayload>) =>
    request<Expense>(`/expenses/${id}`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    }),

  deleteExpense: (id: number) =>
    request<void>(`/expenses/${id}`, { method: "DELETE" }),
};

