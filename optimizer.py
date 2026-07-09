import numpy as np


def optimize_portfolio(returns, simulations=5000, risk_free_rate=0.05):
    """
    Monte Carlo Portfolio Optimization
    Maximizes Sharpe Ratio.
    """

    num_assets = len(returns.columns)

    annual_returns = returns.mean() * 252
    covariance = returns.cov() * 252

    best_sharpe = -np.inf
    best_result = None

    for _ in range(simulations):

        # Random portfolio weights
        weights = np.random.random(num_assets)
        weights /= np.sum(weights)

        # Portfolio return
        portfolio_return = np.dot(weights, annual_returns)

        # Portfolio volatility
        portfolio_volatility = np.sqrt(
            np.dot(
                weights.T,
                np.dot(covariance, weights)
            )
        )

        # Avoid division by zero
        if portfolio_volatility == 0:
            continue

        # Sharpe Ratio
        sharpe = (
            portfolio_return - risk_free_rate
        ) / portfolio_volatility

        if sharpe > best_sharpe:
            best_sharpe = sharpe
            best_result = {
                "return": portfolio_return,
                "volatility": portfolio_volatility,
                "sharpe": sharpe,
                "weights": weights
            }

    return best_result