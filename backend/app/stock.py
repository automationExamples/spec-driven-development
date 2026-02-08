from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
import yfinance as yf

stock_bp = Blueprint("stock", __name__)


def fetch_stock_price(symbol):
    """Fetch current stock price for a given symbol using yfinance."""
    ticker = yf.Ticker(symbol)
    info = ticker.fast_info

    current_price = getattr(info, "last_price", None)
    previous_close = getattr(info, "previous_close", None)
    market_cap = getattr(info, "market_cap", None)

    if current_price is None and previous_close is None:
        return None

    return {
        "symbol": symbol.upper(),
        "price": round(current_price, 2) if current_price else None,
        "previous_close": round(previous_close, 2) if previous_close else None,
        "market_cap": market_cap,
        "currency": getattr(info, "currency", "USD"),
    }


@stock_bp.route("/price", methods=["GET"])
@jwt_required()
def get_stock_price():
    symbol = request.args.get("symbol")

    if not symbol:
        return jsonify({"error": "Stock symbol is required"}), 400

    symbol = symbol.strip().upper()

    if not symbol.isalpha() or len(symbol) > 5:
        return jsonify({"error": "Invalid stock symbol"}), 400

    try:
        stock_data = fetch_stock_price(symbol)

        if stock_data is None:
            return jsonify({"error": f"Could not find stock data for {symbol}"}), 404

        return jsonify({"stock": stock_data}), 200

    except Exception as e:
        return jsonify({"error": f"Failed to fetch stock data: {str(e)}"}), 500
