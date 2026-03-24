import { render, screen, fireEvent } from '@testing-library/react';
import { expect, test, vi } from 'vitest';
import TaskForm from '../components/TaskForm';

test('clears inputs after successful submission', async () => {
  const handleSubmit = vi.fn();
  render(<TaskForm onSubmit={handleSubmit} />);

  const input = screen.getByPlaceholderText(/task title/i);
  fireEvent.change(input, { target: { value: 'New Task' } });
  fireEvent.click(screen.getByText(/add task/i));

  expect(handleSubmit).toHaveBeenCalledWith({ title: 'New Task', description: undefined });
  expect(input).toHaveValue(''); // Requirement: Form clears after submit
});