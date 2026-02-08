from unittest.mock import patch, MagicMock


class TestStockPrice:
    def test_get_stock_price_no_symbol(self, client, auth_header):
        response = client.get("/api/stock/price", headers=auth_header)
        assert response.status_code == 400
        assert "required" in response.get_json()["error"]

    def test_get_stock_price_invalid_symbol(self, client, auth_header):
        response = client.get("/api/stock/price?symbol=123", headers=auth_header)
        assert response.status_code == 400
        assert "Invalid" in response.get_json()["error"]

    def test_get_stock_price_symbol_too_long(self, client, auth_header):
        response = client.get("/api/stock/price?symbol=ABCDEF", headers=auth_header)
        assert response.status_code == 400
        assert "Invalid" in response.get_json()["error"]

    def test_get_stock_price_unauthorized(self, client):
        response = client.get("/api/stock/price?symbol=AAPL")
        assert response.status_code == 401

    @patch("app.stock.fetch_stock_price")
    def test_get_stock_price_success(self, mock_fetch, client, auth_header):
        mock_fetch.return_value = {
            "symbol": "AAPL",
            "price": 150.25,
            "previous_close": 149.50,
            "market_cap": 2500000000000,
            "currency": "USD",
        }
        response = client.get("/api/stock/price?symbol=AAPL", headers=auth_header)
        assert response.status_code == 200
        data = response.get_json()
        assert data["stock"]["symbol"] == "AAPL"
        assert data["stock"]["price"] == 150.25
        mock_fetch.assert_called_once_with("AAPL")

    @patch("app.stock.fetch_stock_price")
    def test_get_stock_price_not_found(self, mock_fetch, client, auth_header):
        mock_fetch.return_value = None
        response = client.get("/api/stock/price?symbol=ZZZZZ", headers=auth_header)
        assert response.status_code == 404

    @patch("app.stock.fetch_stock_price")
    def test_get_stock_price_api_error(self, mock_fetch, client, auth_header):
        mock_fetch.side_effect = Exception("API Error")
        response = client.get("/api/stock/price?symbol=AAPL", headers=auth_header)
        assert response.status_code == 500

    @patch("app.stock.fetch_stock_price")
    def test_get_stock_price_lowercase_symbol(self, mock_fetch, client, auth_header):
        mock_fetch.return_value = {
            "symbol": "MSFT",
            "price": 300.00,
            "previous_close": 299.00,
            "market_cap": 2000000000000,
            "currency": "USD",
        }
        response = client.get("/api/stock/price?symbol=msft", headers=auth_header)
        assert response.status_code == 200
        mock_fetch.assert_called_once_with("MSFT")


class TestFetchStockPrice:
    @patch("app.stock.yf.Ticker")
    def test_fetch_stock_price_returns_data(self, mock_ticker_class, app):
        mock_info = MagicMock()
        mock_info.last_price = 150.256
        mock_info.previous_close = 149.501
        mock_info.market_cap = 2500000000000
        mock_info.currency = "USD"

        mock_ticker = MagicMock()
        mock_ticker.fast_info = mock_info
        mock_ticker_class.return_value = mock_ticker

        from app.stock import fetch_stock_price

        result = fetch_stock_price("AAPL")

        assert result is not None
        assert result["symbol"] == "AAPL"
        assert result["price"] == 150.26
        assert result["previous_close"] == 149.50
        assert result["currency"] == "USD"

    @patch("app.stock.yf.Ticker")
    def test_fetch_stock_price_no_data(self, mock_ticker_class, app):
        mock_info = MagicMock()
        mock_info.last_price = None
        mock_info.previous_close = None
        mock_info.market_cap = None
        mock_info.currency = "USD"
        # Override getattr behavior for None values
        type(mock_info).last_price = None
        type(mock_info).previous_close = None

        mock_ticker = MagicMock()
        mock_ticker.fast_info = mock_info
        mock_ticker_class.return_value = mock_ticker

        from app.stock import fetch_stock_price

        # When both last_price and previous_close are None via getattr, returns None
        with patch("app.stock.getattr", side_effect=[None, None, None]) as mock_getattr:
            # We need a different approach - let's mock the fast_info object properly
            pass

        # Simpler: just ensure we test the function handles missing data
        mock_info_empty = MagicMock(spec=[])  # No attributes at all
        mock_ticker.fast_info = mock_info_empty

        result = fetch_stock_price("INVALID")
        assert result is None
