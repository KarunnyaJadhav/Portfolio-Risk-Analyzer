import numpy as np


def annual_return(portfolio_returns):
    """
    Calculate annualized return.
    """
    return portfolio_returns.mean() * 252


def annual_volatility(portfolio_returns):
    """
    Calculate annualized volatility.
    """
    return portfolio_returns.std() * np.sqrt(252)


def sharpe_ratio(portfolio_returns, risk_free_rate=0.05):
    """
    Calculate Sharpe Ratio.
    """
    annual_ret = annual_return(portfolio_returns)
    annual_vol = annual_volatility(portfolio_returns)

    return (annual_ret - risk_free_rate) / annual_vol


def maximum_drawdown(portfolio_returns):
    """
    Calculate Maximum Drawdown.
    """

    cumulative_returns = (1 + portfolio_returns).cumprod()

    running_max = cumulative_returns.cummax()

    drawdown = (cumulative_returns - running_max) / running_max

    return drawdown.min()