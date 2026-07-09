import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date, timedelta

from portfolio import (
    get_stock_data,
    calculate_daily_returns,
    calculate_portfolio_returns,
)

from metrics import (
    annual_return,
    annual_volatility,
    sharpe_ratio,
    maximum_drawdown,
)

from optimizer import optimize_portfolio

st.set_page_config(
    page_title="Portfolio Risk Analyzer",
    page_icon="📈",
    layout="wide",
)

st.title("📈 Portfolio Risk Analyzer & Optimizer")

st.markdown(
    "Analyze portfolio performance, risk metrics and discover an optimized allocation."
)

# ---------------- Sidebar ---------------- #

st.sidebar.header("Portfolio Settings")

stocks = st.sidebar.multiselect(
    "Select Stocks",
    [
        "RELIANCE.NS",
        "TCS.NS",
        "INFY.NS",
        "HDFCBANK.NS",
        "ICICIBANK.NS",
        "SBIN.NS",
        "LT.NS",
        "ITC.NS",
    ],
    default=[
        "RELIANCE.NS",
        "TCS.NS",
        "INFY.NS",
    ],
)

today = date.today()

start_date = st.sidebar.date_input(
    "Start Date",
    today - timedelta(days=365),
)

end_date = st.sidebar.date_input(
    "End Date",
    today,
)

investment = st.sidebar.number_input(
    "Initial Investment (₹)",
    min_value=10000,
    value=100000,
    step=10000,
)

analyze = st.sidebar.button("Analyze Portfolio")

# ---------------- Analysis ---------------- #

if analyze:

    if len(stocks) < 2:
        st.warning("Please select at least two stocks.")
        st.stop()

    with st.spinner("Downloading market data..."):

        data = get_stock_data(
            stocks,
            start_date,
            end_date,
        )

    returns = calculate_daily_returns(data)

    portfolio = calculate_portfolio_returns(returns)

    portfolio_growth = (1 + portfolio).cumprod()

    current_value = investment * portfolio_growth.iloc[-1]

    profit = current_value - investment

    optimized = optimize_portfolio(returns)

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "💰 Current Portfolio Value",
            f"₹{current_value:,.0f}",
        )

        st.metric(
            "📈 Annual Return",
            f"{annual_return(portfolio)*100:.2f}%",
        )

    with col2:

        st.metric(
            "💵 Profit / Loss",
            f"₹{profit:,.0f}",
        )

        st.metric(
            "📉 Volatility",
            f"{annual_volatility(portfolio)*100:.2f}%",
        )

    with col3:

        st.metric(
            "⭐ Sharpe Ratio",
            f"{sharpe_ratio(portfolio):.2f}",
        )

        st.metric(
            "⚠️ Maximum Drawdown",
            f"{maximum_drawdown(portfolio)*100:.2f}%",
        )

    st.divider()

    st.subheader("🚀 Optimized Portfolio")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Expected Return",
            f"{optimized['return']*100:.2f}%"
        )

    with c2:
        st.metric(
            "Expected Volatility",
            f"{optimized['volatility']*100:.2f}%"
        )

    with c3:
        st.metric(
            "Optimized Sharpe",
            f"{optimized['sharpe']:.2f}"
        )

    st.subheader("📊 Recommended Allocation")

    allocation_df = pd.DataFrame(
        {
            "Stock": stocks,
            "Weight (%)": [
                round(w * 100, 2)
                for w in optimized["weights"]
            ],
        }
    )

    st.dataframe(
        allocation_df,
        use_container_width=True,
        hide_index=True,
    )
        # ---------------- Portfolio Growth ---------------- #

    st.divider()

    st.subheader("📈 Portfolio Growth")

    growth_df = pd.DataFrame({
        "Date": portfolio_growth.index,
        "Portfolio Value": investment * portfolio_growth.values
    })

    fig_growth = px.line(
        growth_df,
        x="Date",
        y="Portfolio Value",
        title="Portfolio Value Over Time"
    )

    st.plotly_chart(fig_growth, use_container_width=True)

    # ---------------- Allocation Pie Chart ---------------- #

    st.subheader("🥧 Recommended Allocation")

    pie_df = pd.DataFrame({
        "Stock": stocks,
        "Allocation": optimized["weights"]
    })

    fig_pie = px.pie(
        pie_df,
        names="Stock",
        values="Allocation",
        hole=0.45,
        title="Optimized Portfolio Allocation"
    )

    st.plotly_chart(fig_pie, use_container_width=True)

    # ---------------- Correlation Heatmap ---------------- #

    st.subheader("🔥 Correlation Heatmap")

    corr = returns.corr()

    fig_heat = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        aspect="auto"
    )

    st.plotly_chart(fig_heat, use_container_width=True)

    # ---------------- Best & Worst Performer ---------------- #

    performance = (
        (data.iloc[-1] / data.iloc[0]) - 1
    ) * 100

    best_stock = performance.idxmax()
    worst_stock = performance.idxmin()

    c4, c5 = st.columns(2)

    with c4:
        st.success(
            f"🏆 Best Performer\n\n{best_stock}\n\n{performance.max():.2f}%"
        )

    with c5:
        st.error(
            f"📉 Worst Performer\n\n{worst_stock}\n\n{performance.min():.2f}%"
        )

    # ---------------- Stock Price History ---------------- #

    st.subheader("📊 Stock Price History")

    price_df = data.reset_index()

    fig_price = px.line(
        price_df,
        x=price_df.columns[0],
        y=price_df.columns[1:],
        title="Historical Stock Prices"
    )

    st.plotly_chart(fig_price, use_container_width=True)

    # ---------------- Portfolio Summary ---------------- #

    st.subheader("📋 Portfolio Summary")

    summary = pd.DataFrame({
        "Metric": [
            "Initial Investment",
            "Current Value",
            "Profit / Loss",
            "Annual Return",
            "Volatility",
            "Sharpe Ratio",
            "Maximum Drawdown"
        ],
        "Value": [
            f"₹{investment:,.0f}",
            f"₹{current_value:,.0f}",
            f"₹{profit:,.0f}",
            f"{annual_return(portfolio)*100:.2f}%",
            f"{annual_volatility(portfolio)*100:.2f}%",
            f"{sharpe_ratio(portfolio):.2f}",
            f"{maximum_drawdown(portfolio)*100:.2f}%"
        ]
    })

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.success("✅ Portfolio analysis completed successfully!")