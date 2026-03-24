import React from "react";
import type { Task, TaskStatus } from "../types/task";

interface Props {
  task: Task;
  onUpdate: (id: number, status: TaskStatus) => void;
  onDelete: (id: number) => void;
}

const STATUS_NEXT: Record<TaskStatus, TaskStatus> = {
  pending: "in_progress",
  in_progress: "done",
  done: "pending",
};

const STATUS_LABEL: Record<TaskStatus, string> = {
  pending: "Pending",
  in_progress: "In Progress",
  done: "Done",
};

const STATUS_COLOR: Record<TaskStatus, string> = {
  pending: "#6b7280",
  in_progress: "#2563eb",
  done: "#16a34a",
};

const STATUS_NEXT_LABEL: Record<TaskStatus, string> = {
  pending: "Start →",
  in_progress: "Complete →",
  done: "Reset →",
};

const styles: Record<string, React.CSSProperties> = {
  card: {
    background: "white",
    borderRadius: 8,
    padding: 16,
    boxShadow: "0 1px 3px rgba(0,0,0,.12)",
    display: "flex",
    flexDirection: "column",
    gap: 8,
  },
  header: { display: "flex", justifyContent: "space-between", alignItems: "flex-start" },
  title: { fontWeight: 600, fontSize: 15 },
  description: { fontSize: 13, color: "#6b7280" },
  footer: { display: "flex", gap: 8, marginTop: 4 },
  advanceBtn: {
    padding: "4px 12px",
    fontSize: 12,
    border: "1px solid #d1d5db",
    borderRadius: 4,
    cursor: "pointer",
    background: "white",
  },
  deleteBtn: {
    padding: "4px 12px",
    fontSize: 12,
    border: "none",
    borderRadius: 4,
    cursor: "pointer",
    background: "#fee2e2",
    color: "#dc2626",
  },
};

export default function TaskCard({ task, onUpdate, onDelete }: Props) {
  const badgeStyle: React.CSSProperties = {
    fontSize: 11,
    fontWeight: 600,
    padding: "2px 8px",
    borderRadius: 12,
    background: STATUS_COLOR[task.status] + "22",
    color: STATUS_COLOR[task.status],
    whiteSpace: "nowrap",
  };

  return (
    <div style={styles.card} data-testid="task-card">
      <div style={styles.header}>
        <span style={styles.title}>{task.title}</span>
        <span style={badgeStyle} aria-label={`Status: ${STATUS_LABEL[task.status]}`}>
          {STATUS_LABEL[task.status]}
        </span>
      </div>
      {task.description && (
        <p style={styles.description}>{task.description}</p>
      )}
      <div style={styles.footer}>
        <button
          style={styles.advanceBtn}
          onClick={() => onUpdate(task.id, STATUS_NEXT[task.status])}
          aria-label={`Advance status to ${STATUS_NEXT[task.status]}`}
        >
          {STATUS_NEXT_LABEL[task.status]}
        </button>
        <button
          style={styles.deleteBtn}
          onClick={() => onDelete(task.id)}
          aria-label="Delete task"
        >
          Delete
        </button>
      </div>
    </div>
  );
}
