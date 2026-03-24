import type { Task, TaskCreate, TaskStatus, TaskUpdate } from "../types/task";

const BASE = "http://localhost:8000";

async function handleResponse<T>(res: Response): Promise<T> {
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`HTTP ${res.status}: ${text}`);
  }
  // 204 No Content has no body
  if (res.status === 204) return undefined as unknown as T;
  return res.json() as Promise<T>;
}

export async function fetchTasks(status?: TaskStatus | "all"): Promise<Task[]> {
  const url = new URL(`${BASE}/tasks`);
  if (status && status !== "all") url.searchParams.set("status", status);
  return handleResponse<Task[]>(await fetch(url.toString()));
}

export async function createTask(data: TaskCreate): Promise<Task> {
  return handleResponse<Task>(
    await fetch(`${BASE}/tasks`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    })
  );
}

export async function updateTask(id: number, data: TaskUpdate): Promise<Task> {
  return handleResponse<Task>(
    await fetch(`${BASE}/tasks/${id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    })
  );
}

export async function deleteTask(id: number): Promise<void> {
  return handleResponse<void>(
    await fetch(`${BASE}/tasks/${id}`, { method: "DELETE" })
  );
}
