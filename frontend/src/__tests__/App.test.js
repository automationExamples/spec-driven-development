import React from 'react';
import { render, screen } from '@testing-library/react';
import App from '../App';

describe('App Component', () => {
  beforeEach(() => {
    localStorage.clear();
  });

  test('renders the app header', () => {
    render(<App />);
    expect(screen.getByText(/stock price lookup/i)).toBeInTheDocument();
  });

  test('shows register links when not authenticated', () => {
    render(<App />);
    expect(screen.getByText('Register')).toBeInTheDocument();
  });

  test('shows welcome message and logout when authenticated', () => {
    localStorage.setItem('user', JSON.stringify({ username: 'testuser' }));
    localStorage.setItem('access_token', 'test-token');

    render(<App />);
    expect(screen.getByText(/welcome, testuser/i)).toBeInTheDocument();
    expect(screen.getByText(/logout/i)).toBeInTheDocument();
  });
});
