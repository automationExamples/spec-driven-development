import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { BrowserRouter } from 'react-router-dom';
import Login from '../components/Login';
import * as api from '../api';

jest.mock('../api');

const renderLogin = (onLogin = jest.fn()) => {
  return render(
    <BrowserRouter>
      <Login onLogin={onLogin} />
    </BrowserRouter>
  );
};

describe('Login Component', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders login form', () => {
    renderLogin();
    expect(screen.getByRole('heading', { name: /login/i })).toBeInTheDocument();
    expect(screen.getByLabelText(/username/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/password/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /login/i })).toBeInTheDocument();
  });

  test('renders link to register page', () => {
    renderLogin();
    expect(screen.getByText(/register here/i)).toBeInTheDocument();
  });

  test('successful login calls onLogin', async () => {
    const onLogin = jest.fn();
    api.login.mockResolvedValue({
      data: {
        access_token: 'test-token',
        user: { id: 1, username: 'testuser', email: 'test@example.com' },
      },
    });

    renderLogin(onLogin);

    await userEvent.type(screen.getByLabelText(/username/i), 'testuser');
    await userEvent.type(screen.getByLabelText(/password/i), 'password123');
    fireEvent.click(screen.getByRole('button', { name: /login/i }));

    await waitFor(() => {
      expect(api.login).toHaveBeenCalledWith('testuser', 'password123');
      expect(onLogin).toHaveBeenCalledWith(
        { id: 1, username: 'testuser', email: 'test@example.com' },
        'test-token'
      );
    });
  });

  test('displays error on failed login', async () => {
    api.login.mockRejectedValue({
      response: { data: { error: 'Invalid username or password' } },
    });

    renderLogin();

    await userEvent.type(screen.getByLabelText(/username/i), 'baduser');
    await userEvent.type(screen.getByLabelText(/password/i), 'badpass');
    fireEvent.click(screen.getByRole('button', { name: /login/i }));

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Invalid username or password');
    });
  });

  test('displays generic error when no response data', async () => {
    api.login.mockRejectedValue(new Error('Network Error'));

    renderLogin();

    await userEvent.type(screen.getByLabelText(/username/i), 'user');
    await userEvent.type(screen.getByLabelText(/password/i), 'pass');
    fireEvent.click(screen.getByRole('button', { name: /login/i }));

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Login failed');
    });
  });

  test('shows loading state while logging in', async () => {
    api.login.mockImplementation(
      () => new Promise((resolve) => setTimeout(resolve, 1000))
    );

    renderLogin();

    await userEvent.type(screen.getByLabelText(/username/i), 'user');
    await userEvent.type(screen.getByLabelText(/password/i), 'pass');
    fireEvent.click(screen.getByRole('button', { name: /login/i }));

    expect(screen.getByRole('button')).toHaveTextContent('Logging in...');
    expect(screen.getByRole('button')).toBeDisabled();
  });
});
