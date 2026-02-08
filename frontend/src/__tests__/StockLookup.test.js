import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import StockLookup from '../components/StockLookup';
import * as api from '../api';

jest.mock('../api');

describe('StockLookup Component', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders stock lookup form', () => {
    render(<StockLookup />);
    expect(screen.getByRole('heading', { name: /stock price lookup/i })).toBeInTheDocument();
    expect(screen.getByLabelText(/stock symbol/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /search/i })).toBeInTheDocument();
  });

  test('displays stock data on successful search', async () => {
    api.getStockPrice.mockResolvedValue({
      data: {
        stock: {
          symbol: 'AAPL',
          price: 150.25,
          previous_close: 149.5,
          market_cap: 2500000000000,
          currency: 'USD',
        },
      },
    });

    render(<StockLookup />);

    await userEvent.type(screen.getByLabelText(/stock symbol/i), 'AAPL');
    fireEvent.click(screen.getByRole('button', { name: /search/i }));

    await waitFor(() => {
      expect(screen.getByTestId('stock-result')).toBeInTheDocument();
      expect(screen.getByText('AAPL')).toBeInTheDocument();
      expect(screen.getByText('$150.25')).toBeInTheDocument();
      expect(screen.getByText('$149.50')).toBeInTheDocument();
      expect(screen.getByText('$2.50T')).toBeInTheDocument();
    });
  });

  test('displays error on failed search', async () => {
    api.getStockPrice.mockRejectedValue({
      response: { data: { error: 'Could not find stock data for XYZ' } },
    });

    render(<StockLookup />);

    await userEvent.type(screen.getByLabelText(/stock symbol/i), 'XYZ');
    fireEvent.click(screen.getByRole('button', { name: /search/i }));

    await waitFor(() => {
      expect(screen.getByRole('alert')).toHaveTextContent('Could not find stock data for XYZ');
    });
  });

  test('converts input to uppercase', async () => {
    render(<StockLookup />);
    const input = screen.getByLabelText(/stock symbol/i);
    await userEvent.type(input, 'aapl');
    expect(input).toHaveValue('AAPL');
  });

  test('shows loading state during search', async () => {
    api.getStockPrice.mockImplementation(
      () => new Promise((resolve) => setTimeout(resolve, 1000))
    );

    render(<StockLookup />);

    await userEvent.type(screen.getByLabelText(/stock symbol/i), 'AAPL');
    fireEvent.click(screen.getByRole('button', { name: /search/i }));

    expect(screen.getByRole('button')).toHaveTextContent('Loading...');
    expect(screen.getByRole('button')).toBeDisabled();
  });

  test('formats market cap in billions', async () => {
    api.getStockPrice.mockResolvedValue({
      data: {
        stock: {
          symbol: 'MSFT',
          price: 300.0,
          previous_close: 299.0,
          market_cap: 500000000,
          currency: 'USD',
        },
      },
    });

    render(<StockLookup />);

    await userEvent.type(screen.getByLabelText(/stock symbol/i), 'MSFT');
    fireEvent.click(screen.getByRole('button', { name: /search/i }));

    await waitFor(() => {
      expect(screen.getByText('$500.00M')).toBeInTheDocument();
    });
  });

  test('clears previous results on new search', async () => {
    api.getStockPrice
      .mockResolvedValueOnce({
        data: {
          stock: {
            symbol: 'AAPL',
            price: 150.25,
            previous_close: 149.5,
            market_cap: 2500000000000,
            currency: 'USD',
          },
        },
      })
      .mockRejectedValueOnce({
        response: { data: { error: 'Not found' } },
      });

    render(<StockLookup />);

    const input = screen.getByLabelText(/stock symbol/i);

    // First search
    await userEvent.type(input, 'AAPL');
    fireEvent.click(screen.getByRole('button', { name: /search/i }));
    await waitFor(() => {
      expect(screen.getByTestId('stock-result')).toBeInTheDocument();
    });

    // Second search that fails
    await userEvent.clear(input);
    await userEvent.type(input, 'BAD');
    fireEvent.click(screen.getByRole('button', { name: /search/i }));
    await waitFor(() => {
      expect(screen.queryByTestId('stock-result')).not.toBeInTheDocument();
      expect(screen.getByRole('alert')).toBeInTheDocument();
    });
  });
});
