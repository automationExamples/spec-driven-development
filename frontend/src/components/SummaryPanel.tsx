import { Summary, CATEGORIES } from "../api";

interface Props {
  summary: Summary;
}

const CATEGORY_LABELS: Record<string, string> = {
  food: "🍔 Food",
  transport: "🚗 Transport",
  entertainment: "🎬 Entertainment",
  shopping: "🛍️ Shopping",
  health: "💊 Health",
  bills: "🧾 Bills",
  other: "📦 Other",
};

export default function SummaryPanel({ summary }: Props) {
  const hasExpenses = summary.total > 0;

  return (
    <div className="summary-panel" data-testid="summary-panel">
      <div className="summary-total">
        <span>Total Spent</span>
        <strong data-testid="summary-total">${summary.total.toFixed(2)}</strong>
      </div>
      {hasExpenses && (
        <div className="summary-breakdown">
          {CATEGORIES.filter((c) => summary.by_category[c]).map((cat) => (
            <div key={cat} className="summary-row" data-testid={`summary-cat-${cat}`}>
              <span>{CATEGORY_LABELS[cat]}</span>
              <span data-testid={`summary-amount-${cat}`}>${(summary.by_category[cat] ?? 0).toFixed(2)}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

