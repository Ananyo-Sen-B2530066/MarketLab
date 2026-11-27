import numpy as np
import pandas as pd
from scipy.stats import norm


def run_random_walk_analysis(prices, returns):
    prices = prices.dropna()
    returns = returns.dropna()

    variance_ratios = {}

    daily_variance = returns.var()

    for q in [2, 5, 10]:
        aggregated_returns = returns.rolling(q).sum().dropna()

        multi_period_variance = aggregated_returns.var()

        variance_ratio = multi_period_variance / (q * daily_variance)

        variance_ratios[q] = variance_ratio

    return {
        "variance_ratios": variance_ratios
    }

def run_lo_mackinlay_test(returns, q=2):
    returns = np.asarray(returns, dtype=float)
    returns = returns[~np.isnan(returns)]

    n = len(returns)
    mean_return = np.mean(returns)

    centered_returns = returns - mean_return

    # Variance Ratio
    daily_variance = np.var(returns, ddof=1)

    q_period_returns = pd.Series(returns).rolling(q).sum().dropna()
    q_period_variance = np.var(q_period_returns, ddof=1)

    variance_ratio = q_period_variance / (q * daily_variance)

    # Heteroskedasticity-robust variance of the VR estimator
    delta_sum = 0

    squared_centered = centered_returns ** 2
    denominator = np.sum(squared_centered) ** 2

    for j in range(1, q):
        weight = (2 * (q - j) / q) ** 2

        product_sum = np.sum(
            squared_centered[j:] * squared_centered[:-j]
        )

        delta_j = product_sum / denominator

        delta_sum += weight * delta_j

    # Test statistic
    z_stat = (variance_ratio - 1) / np.sqrt(delta_sum)

    # Two-sided p-value
    p_value = 2 * (1 - norm.cdf(abs(z_stat)))

    return {
        "variance_ratio": variance_ratio,
        "z_statistic": z_stat,
        "p_value": p_value,
        "q": q
    }