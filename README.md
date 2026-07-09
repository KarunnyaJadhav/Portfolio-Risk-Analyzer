# 📈 Portfolio Risk Analyzer & Optimizer

An interactive web application built using **Python** and **Streamlit** that helps analyze stock portfolios using modern portfolio analytics and optimization techniques.

## Features

- Live stock data from Yahoo Finance
- Portfolio performance analysis
- Annual Return calculation
- Annual Volatility calculation
- Sharpe Ratio
- Maximum Drawdown
- Portfolio Growth Visualization
- Correlation Heatmap
- Historical Stock Price Charts
- Monte Carlo Portfolio Optimization
- Recommended Portfolio Allocation
- Interactive Dashboard

## Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- SciPy
- yfinance

## Project Structure

```
Portfolio-Risk-Analyzer/
│
├── app.py
├── portfolio.py
├── metrics.py
├── optimizer.py
├── requirements.txt
└── README.md
```

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Metrics Used

- Annual Return
- Annual Volatility
- Sharpe Ratio
- Maximum Drawdown

## Portfolio Optimization

The application performs Monte Carlo simulations to generate thousands of random portfolios and recommends the allocation with the highest Sharpe Ratio.

## Author

Karunnya Jadhav
B.Tech Petroleum Engineering
IIT (ISM) Dhanbad