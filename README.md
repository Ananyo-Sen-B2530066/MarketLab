# MarketLab — Quantitative Finance Research Dashboard

A quantitative finance dashboard built with Python and Streamlit for exploring financial markets, analysing return distributions, modelling volatility, simulating price dynamics, detecting market regimes, and evaluating forecasting models.

MarketLab combines statistical analysis and econometric modelling with an interactive dashboard interface, designed to make quantitative financial research accessible and intuitive.

## Overview

MarketLab provides an interactive environment for studying financial market behaviour through historical market data, statistical analysis, simulations, volatility modelling, regime detection, and forecasting.

The dashboard supports both **historical CSV datasets** and **live market data**, allowing users to explore different assets and conduct empirical analysis.

## Features

- **Market Overview** — Key performance indicators, price history, daily returns, and rolling volatility.
- **Market Explorer** — Interactive exploration of financial instruments and historical market behaviour.
- **Statistical Lab** — Statistical analysis of returns and tests for financial time-series properties.
- **Simulation Lab** — Financial price simulations using stochastic processes, including Geometric Brownian Motion.
- **Volatility Lab** — Volatility analysis and ARCH/GARCH-based modelling.
- **Regime Detection** — Identification and analysis of different market behaviour regimes.
- **Forecast Evaluation** — Out-of-sample volatility forecast evaluation, model comparison, and future price projections.
- **Research Insights** — Consolidated analytical insights from the market data and modelling tools.
- **Live Market Data** — Fetch market data using Yahoo Finance via `yfinance`.
- **CSV Data Support** — Ability to work with locally stored historical datasets.

## Analytical Framework

MarketLab incorporates several quantitative finance techniques:

- Simple returns and logarithmic returns
- Descriptive statistics of return distributions
- Skewness and kurtosis analysis
- Statistical tests for return characteristics
- Brownian motion and Geometric Brownian Motion (GBM)
- ARCH effect testing
- GARCH(1,1) volatility modelling
- Gaussian and Student-t distributions
- Autoregressive mean specifications
- Market regime analysis
- Out-of-sample forecasting evaluation

### Forecast Evaluation

The Forecast Evaluation module compares volatility forecasts using:

- 20-day rolling historical variance benchmark
- GARCH(1,1) with constant mean
- GARCH(1,1) with AR(1) mean
- GARCH(1,1) with AR(5) mean

Forecast performance is assessed using:

- **MSE** — Mean Squared Error
- **MAE** — Mean Absolute Error
- **QLIKE** — Quasi-Likelihood loss

The module also provides a future price forecast using an AR(1)-GARCH(1,1) framework, with a projected price path and forecast uncertainty bands across different forecast horizons.

## Supported Instruments

The dashboard currently supports selected Indian market indices and equities, including:

- NIFTY 50
- Bank NIFTY
- NIFTY IT
- NIFTY Pharma
- Reliance Industries
- HDFC Bank
- ICICI Bank
- Infosys
- ITC
- TCS

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard framework |
| Pandas | Data processing and manipulation |
| NumPy | Numerical computations |
| Plotly | Interactive data visualisation |
| `arch` | ARCH/GARCH econometric modelling |
| yfinance | Live financial market data |

## Project Structure

```text
MarketLab/
│
├── app.py
├── config.py
├── data_loader.py
├── live_data.py
├── forecast_model.py
│
├── components/
│   └── sidebar.py
│
├── pages/
│   ├── overview.py
│   ├── market_explorer.py
│   ├── statistical_lab.py
│   ├── simulation_lab.py
│   ├── volatility_lab.py
│   ├── regime_detection.py
│   ├── forecast_evaluation.py
│   └── research_insights.py
│
├── analytics/
│
├── data/
│   └── *.csv
│
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/MarketLab.git
cd MarketLab
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run MarketLab

```bash
streamlit run app.py
```

The dashboard will open in your browser, typically at:

```text
http://localhost:8501
```

## Data Sources

MarketLab supports:

- Local historical datasets in CSV format
- Live market data retrieved through Yahoo Finance using `yfinance`

Live data availability and historical coverage depend on the selected instrument and the upstream data provider.

## Disclaimer

MarketLab is an educational and research-oriented quantitative finance project.

Forecasts, simulations, statistical models, and analytical outputs are intended for research and informational purposes only. They should not be interpreted as investment advice, recommendations, or guarantees of future market performance.

## Author

Developed as a quantitative finance and data science research project, combining financial econometrics, statistical analysis, simulation, and interactive data visualisation.

---

*Exploring markets through data, models, and quantitative research.*
