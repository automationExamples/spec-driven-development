import { useState, useEffect, useCallback } from "react";
import { api, Expense, Summary, ExpensePayload } from "./api";
import SummaryPanel from "./components/SummaryPanel";
import ExpenseForm from "./components/ExpenseForm";
import ExpenseItem from "./components/ExpenseItem";
import FilterBar from "./components/FilterBar";
import "./App.css";

const EMPTY_SUMMARY: Summary = { total: 0, by_category: {} };

export default function App() {
  const [expenses, setExpenses] = useState<Expense[]>([]);
  const [summary, setSummary] = useState<Summary>(EMPTY_SUMMARY);
  const [activeCategory, setActiveCategory] = useState("");
  const [searchTerm, setSearchTerm] = useState("");
  const [loading, setLoading] = useState(true);

  const refresh = useCallback(async (cat: string, search: string) => {
    setLoading(true);
    try {
      const [exps, sum] = await Promise.all([
        api.getExpenses({ category: cat || undefined, search: search || undefined }),
        api.getSummary(),
      ]);
      setExpenses(exps);
      setSummary(sum);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    refresh(activeCategory, searchTerm);
  }, [activeCategory, searchTerm, refresh]);

  const handleCreate = async (payload: ExpensePayload) => {
    await api.createExpense(payload);
    await refresh(activeCategory, searchTerm);
  };

  const handleUpdate = async (id: number, payload: Partial<ExpensePayload>) => {
    await api.updateExpense(id, payload);
    await refresh(activeCategory, searchTerm);
  };

  const handleDelete = async (id: number) => {
    await api.deleteExpense(id);
    await refresh(activeCategory, searchTerm);
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>💸 Expense Tracker 💸</h1>
      </header>

      <main className="app-main">
        <SummaryPanel summary={summary} />

        <section className="add-section">
          <h2>Add Expense</h2>
          <ExpenseForm onSubmit={handleCreate} />
        </section>

        <section className="list-section">
          <h2>Expenses</h2>
          <FilterBar
            activeCategory={activeCategory}
            onCategoryChange={(cat) => { setActiveCategory(cat); }}
            onSearch={(term) => { setSearchTerm(term); }}
          />

          {loading ? (
            <p className="state-msg">Loading…</p>
          ) : expenses.length === 0 ? (
            <p className="state-msg empty-state" data-testid="empty-state">
              No expenses found.
            </p>
          ) : (
            <ul className="expense-list" data-testid="expense-list">
              {expenses.map((exp) => (
                <ExpenseItem
                  key={exp.id}
                  expense={exp}
                  onUpdate={handleUpdate}
                  onDelete={handleDelete}
                />
              ))}
            </ul>
          )}
        </section>
      </main>

      <footer className="app-footer">
        Developed By: Anar Rustamov
      </footer>
    </div>
  );
}
