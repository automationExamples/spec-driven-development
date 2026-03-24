import '@testing-library/jest-dom';
import { vi } from 'vitest';

// Mock the API calls so we don't need the backend running for unit tests
vi.mock('../api/tasks', () => ({
  fetchTasks: vi.fn(),
  createTask: vi.fn(),
  updateTask: vi.fn(),
  deleteTask: vi.fn(),
}));