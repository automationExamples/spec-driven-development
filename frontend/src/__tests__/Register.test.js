import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { BrowserRouter } from 'react-router-dom';
import Register from '../components/Register';
import * as api from '../api';

jest.mock('../api');

const renderRegister = (onLogin = jest.fn()) => {
  return render(
    <BrowserRouter>
      <Register onLogin={onLogin} />
    </BrowserRouter>
  );
};

describe('Register Component', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders registration form', () => {
    renderRegister();
    expect(screen.getByRole('heading', { name: /create account/i })).toBeInTheDocument();
    expect(screen.getByLabelText(/^username/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/^password/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/confirm password/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /create account/i })).toBeInTheDocument();
  });

  test('renders link to login page', () => {
    renderRegister();
    expect(screen.getByText(/login here/i)).toBeInTheDocument();
  });

  test('shows error when passwords do not match', async () => {
    renderRegister();

    await userEvent.type(screen.getByLabelText(/^username/i), 'newuser');
    await userEvent.type(screen.getByLabelText(/email/i), 'new@example.com');
    await userEvent.type(screen.getByLabelText(/^password/i), 'password123');
    await userEvent.type(screen.getByLabelText(/confirm password/i), 'password456');
    fireEvent.click(screen.getByRole('button', { name: /create account/i }));

    expect(screen.getByRole('alert')).toHaveTextContent('Passwords do not match');
    expect(api.register).not.toHaveBeenCalled();
  });

  test('successful registration and auto-login', async () => {
    const onLogin = jest.fn();
    api.register.mockResolvedValue({ data: { message: 'User registered' } });
    api.login.mockResolvedValue({
      data: {
        access_token: 'new-token',
        user: { id: 2, username: 'newuser', email: 'new@example.com' },
      },
    });

    renderRegister(onLogin);

    await userEvent.type(screen.getByLabelText(/^username/i), 'newuser');
    await userEvent.type(screen.getByLabelText(/email/i), 'new@example.com');
    await userEvent.type(screen.getByLabelText(/^password/i), 'password123');
    await userEvent.type(screen.getByLabelText(/confirm password/i), 'password123');
    fireEvent.click(screen.getByRole('button', { name: /create account/i }));

    await waitFor(() => {
      expect(api.register).toHaveBeenCalledWith('newuser', 'new@example.com', 'password123');
      expect(api.login).toHaveBeenCalledWith('newuser', 'password123');
      expect(onLogin).toHaveBeenCalledWith(
        { id: 2, username: 'newuser', email: 'new@example.com' },
        'new-token'
      );
    });
  });

  test('displays error on failed registration', async () => {
    api.register.mockRejectedValue({
      response: { data: { error: 'Username already exists' } },
    });

    renderRegister();

    await userEvent.type(screen.getByLabelText(/^username/i), 'existing');
    await userEvent.type(screen.getByLabelText(/email/i), 'e@example.com');
    await userEvent.type(screen.getByLabelText(/^password/i), 'password123');
    await userEvent.type(screen.getByLabelText(/confirm password/i), 'password123');
    fireEvent.click(screen.getByRole('button', { name: /create account/i }));

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Username already exists');
    });
  });
});
