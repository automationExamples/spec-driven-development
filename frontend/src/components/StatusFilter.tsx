import React from "react";
import type { TaskStatus } from "../types/task";

type Filter = TaskStatus | "all";

interface Props {
  active: Filter;
  onChange: (f: Filter) => void;
}

const FILTERS: { value: Filter; label: string }[] = [
  { value: "all", label: "All" },
  { value: "pending", label: "Pending" },
  { value: "in_progress", label: "In Progress" },
  { value: "done", label: "Done" },
];

const styles: Record<string, React.CSSProperties> = {
  bar: { display: "flex", gap: 8, marginBottom: 20 },
  btn: {
    padding: "6px 16px",
    border: "1px solid #ccc",
    borderRadius: 20,
    cursor: "pointer",
    background: "white",
    fontSize: 14,
  },
  active: {
    background: "#2563eb",
    color: "white",
    borderColor: "#2563eb",
  },
};

export default function StatusFilter({ active, onChange }: Props) {
  return (
    <div style={styles.bar} role="group" aria-label="Filter by status">
      {FILTERS.map(({ value, label }) => (
        <button
          key={value}
          style={{ ...styles.btn, ...(active === value ? styles.active : {}) }}
          onClick={() => onChange(value)}
          aria-pressed={active === value}
        >
          {label}
        </button>
      ))}
    </div>
  );
}
