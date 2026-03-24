import { render, screen, fireEvent } from '@testing-library/react';
import { expect, test, vi } from 'vitest';
import TaskCard from '../components/TaskCard';
import { Task } from '../types/task';

const mockTask: Task = {
  id: 1,
  title: 'Test Task',
  description: 'Test Description',
  status: 'pending',
  created_at: new Date().toISOString()
};

test('renders task details and handles status update', () => {
  const onUpdate = vi.fn();
  const onDelete = vi.fn();

  render(<TaskCard task={mockTask} onUpdate={onUpdate} onDelete={onDelete} />);

  // Check if title and status are rendered
  expect(screen.getByText('Test Task')).toBeDefined();
  expect(screen.getByText('Pending')).toBeDefined();

  // Click "Start →" (the advance button for pending status)
  const advanceBtn = screen.getByText('Start →');
  fireEvent.click(advanceBtn);

  // Verify the next status (in_progress) was requested
  expect(onUpdate).toHaveBeenCalledWith(1, 'in_progress');
});

test('calls onDelete when delete button is clicked', () => {
  const onDelete = vi.fn();
  render(<TaskCard task={mockTask} onUpdate={vi.fn()} onDelete={onDelete} />);

  fireEvent.click(screen.getByText('Delete'));
  expect(onDelete).toHaveBeenCalledWith(1);
});