import React, { useState } from 'react';
import { getStockPrice } from '../api';

function StockLookup() {
  const [symbol, setSymbol] = useState('');
  const [stockData, setStockData] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSearch = async (e) => {
    e.preventDefault();
    setError('');
    setStockData(null);
    setLoading(true);

    try {
      const response = await getStockPrice(symbol);
      setStockData(response.data.stock);
    } catch (err) {
      setError(
        err.response?.data?.error || 'Failed to fetch stock data. Please try again.'
      );
    } finally {
      setLoading(false);
    }
  };

  const formatMarketCap = (value) => {
    if (!value) return 'N/A';
    if (value >= 1e12) return `$${(value / 1e12).toFixed(2)}T`;
    if (value >= 1e9) return `$${(value / 1e9).toFixed(2)}B`;
    if (value >= 1e6) return `$${(value / 1e6).toFixed(2)}M`;
    return `$${value.toLocaleString()}`;
  };

  return (
    <div className="stock-container">
      <h2>Stock Price Lookup</h2>
      <form onSubmit={handleSearch} className="stock-search">
        <input
          type="text"
          value={symbol}
          onChange={(e) => setSymbol(e.target.value.toUpperCase())}
          placeholder="Enter symbol (e.g., AAPL)"
          required
          maxLength={5}
          aria-label="Stock symbol"
        />
        <button type="submit" disabled={loading}>
          {loading ? 'Loading...' : 'Search'}
        </button>
      </form>

      {error && <div className="error-message" role="alert">{error}</div>}

      {stockData && (
        <div className="stock-result" data-testid="stock-result">
          <h3>{stockData.symbol}</h3>
          <div className="stock-price">
            {stockData.price ? `$${stockData.price.toFixed(2)}` : 'N/A'}
          </div>
          <div className="stock-details">
            <div className="stock-detail-item">
              <span className="stock-detail-label">Previous Close</span>
              <span className="stock-detail-value">
                {stockData.previous_close ? `$${stockData.previous_close.toFixed(2)}` : 'N/A'}
              </span>
            </div>
            <div className="stock-detail-item">
              <span className="stock-detail-label">Market Cap</span>
              <span className="stock-detail-value">
                {formatMarketCap(stockData.market_cap)}
              </span>
            </div>
            <div className="stock-detail-item">
              <span className="stock-detail-label">Currency</span>
              <span className="stock-detail-value">{stockData.currency}</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default StockLookup;
