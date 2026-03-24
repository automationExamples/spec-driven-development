import React, { useEffect, useState } from "react";
import type { Task, TaskCreate, TaskStatus } from "./types/task";
import { createTask, deleteTask, fetchTasks, updateTask } from "./api/tasks";
import StatusFilter from "./components/StatusFilter";
import TaskForm from "./components/TaskForm";
import TaskList from "./components/TaskList";

type Filter = TaskStatus | "all";

const styles: Record<string, React.CSSProperties> = {
  app: { maxWidth: 680, margin: "40px auto", padding: "0 16px" },
  heading: { fontSize: 24, fontWeight: 700, marginBottom: 24 },
  error: {
    background: "#fee2e2",
    color: "#dc2626",
    padding: "10px 16px",
    borderRadius: 6,
    marginBottom: 16,
    fontSize: 14,
  },
  loading: { textAlign: "center", color: "#9ca3af", padding: "40px 0" },
};

export default function App() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [filter, setFilter] = useState<Filter>("all");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setLoading(true);
    setError(null);
    fetchTasks()
      .then(setTasks)
      .catch((e: Error) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  async function handleCreate(data: TaskCreate) {
    try {
      const created = await createTask(data);
      setTasks((prev) => [created, ...prev]);
    } catch (e) {
      setError((e as Error).message);
    }
  }

  async function handleUpdate(id: number, status: TaskStatus) {
    try {
      const updated = await updateTask(id, { status });
      setTasks((prev) => prev.map((t) => (t.id === id ? updated : t)));
    } catch (e) {
      setError((e as Error).message);
    }
  }

  async function handleDelete(id: number) {
    try {
      await deleteTask(id);
      setTasks((prev) => prev.filter((t) => t.id !== id));
    } catch (e) {
      setError((e as Error).message);
    }
  }

  return (
    <main style={styles.app}>
      <h1 style={styles.heading}>Task Manager</h1>

      {error && (
        <div style={styles.error} role="alert">
          {error}
        </div>
      )}

      <TaskForm onSubmit={handleCreate} />
      <StatusFilter active={filter} onChange={setFilter} />

      {loading ? (
        <p style={styles.loading}>Loading tasks…</p>
      ) : (
        <TaskList
          tasks={tasks}
          filter={filter}
          onUpdate={handleUpdate}
          onDelete={handleDelete}
        />
      )}
    </main>
  );
}
