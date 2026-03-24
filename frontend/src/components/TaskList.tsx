import React from "react";
import type { Task, TaskStatus } from "../types/task";
import TaskCard from "./TaskCard";

interface Props {
  tasks: Task[];
  filter: TaskStatus | "all";
  onUpdate: (id: number, status: TaskStatus) => void;
  onDelete: (id: number) => void;
}

const styles: Record<string, React.CSSProperties> = {
  list: { display: "flex", flexDirection: "column", gap: 12 },
  empty: { textAlign: "center", color: "#9ca3af", padding: "40px 0", fontSize: 14 },
};

export default function TaskList({ tasks, filter, onUpdate, onDelete }: Props) {
  const visible =
    filter === "all" ? tasks : tasks.filter((t) => t.status === filter);

  if (visible.length === 0) {
    return (
      <p style={styles.empty}>
        {filter === "all" ? "No tasks yet. Add one above!" : `No ${filter.replace("_", " ")} tasks.`}
      </p>
    );
  }

  return (
    <div style={styles.list}>
      {visible.map((task) => (
        <TaskCard key={task.id} task={task} onUpdate={onUpdate} onDelete={onDelete} />
      ))}
    </div>
  );
}
