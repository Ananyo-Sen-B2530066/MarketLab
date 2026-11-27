import numpy as np


def calculate_return_statistics(returns):
    returns = returns.dropna()

    mean_daily_return = returns.mean()
    daily_volatility = returns.std()
    annualized_volatility = daily_volatility * np.sqrt(252)

    skewness = returns.skew()
    excess_kurtosis = returns.kurtosis()

    return {
        "mean_daily_return": mean_daily_return,
        "daily_volatility": daily_volatility,
        "annualized_volatility": annualized_volatility,
        "skewness": skewness,
        "excess_kurtosis": excess_kurtosis,
        "observations": len(returns)
    }