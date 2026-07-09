import yfinance as yf
import pandas as pd


def get_stock_data(symbols, start_date, end_date):
    """
    Download adjusted closing prices for selected stocks.
    """

    data = yf.download(
        symbols,
        start=start_date,
        end=end_date,
        auto_adjust=True
    )["Close"]

    return data


def calculate_daily_returns(data):
    """
    Calculate daily percentage returns.
    """

    returns = data.pct_change().dropna()

    return returns


def calculate_portfolio_returns(returns):
    """
    Assume equal investment in each stock.
    """

    weights = [1 / len(returns.columns)] * len(returns.columns)

    portfolio_returns = returns.dot(weights)

    return portfolio_returns