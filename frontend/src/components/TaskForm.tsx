import React, { useState } from "react";
import type { TaskCreate } from "../types/task";

interface Props {
  onSubmit: (data: TaskCreate) => void;
}

const styles: Record<string, React.CSSProperties> = {
  form: {
    background: "white",
    padding: 20,
    borderRadius: 8,
    boxShadow: "0 1px 3px rgba(0,0,0,.12)",
    marginBottom: 24,
    display: "flex",
    flexDirection: "column",
    gap: 10,
  },
  input: {
    padding: "8px 12px",
    border: "1px solid #d1d5db",
    borderRadius: 6,
    fontSize: 14,
    width: "100%",
  },
  textarea: {
    padding: "8px 12px",
    border: "1px solid #d1d5db",
    borderRadius: 6,
    fontSize: 14,
    width: "100%",
    resize: "vertical",
    minHeight: 64,
  },
  btn: {
    padding: "8px 20px",
    background: "#2563eb",
    color: "white",
    border: "none",
    borderRadius: 6,
    cursor: "pointer",
    fontSize: 14,
    alignSelf: "flex-start",
  },
};

export default function TaskForm({ onSubmit }: Props) {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");

  function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!title.trim()) return;
    onSubmit({ title: title.trim(), description: description.trim() || undefined });
    setTitle("");
    setDescription("");
  }

  return (
    <form onSubmit={handleSubmit} style={styles.form} aria-label="Create task">
      <input
        style={styles.input}
        placeholder="Task title (required)"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        required
        aria-label="Title"
      />
      <textarea
        style={styles.textarea}
        placeholder="Description (optional)"
        value={description}
        onChange={(e) => setDescription(e.target.value)}
        aria-label="Description"
      />
      <button style={styles.btn} type="submit">
        Add Task
      </button>
    </form>
  );
}
