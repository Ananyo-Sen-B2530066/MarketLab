import pandas as pd
import numpy as np
from arch import arch_model


def generate_price_forecast(returns, last_price, horizon=20):
    """
    Generate future price forecasts using a GARCH AR(1) model.
    """

    returns = returns.dropna()

    # Fit GARCH AR(1) model
    model = arch_model(
        returns,
        mean="AR",
        lags=1,
        vol="GARCH",
        p=1,
        q=1,
        dist="t"
    )

    fitted_model = model.fit(disp="off")

    # Forecast future returns and conditional variance
    forecast = fitted_model.forecast(horizon=horizon)

    mean_returns = forecast.mean.iloc[-1].values
    variance = forecast.variance.iloc[-1].values

    # Convert percentage log returns back to decimal
    mean_returns = mean_returns / 100
    volatility = np.sqrt(variance) / 100

    # Construct forecast price path
    forecast_prices = []
    lower_bounds = []
    upper_bounds = []

    current_price = last_price
    cumulative_variance = 0

    for i in range(horizon):
        current_price *= np.exp(mean_returns[i])
        forecast_prices.append(current_price)

        # Accumulate forecast variance across the horizon
        cumulative_variance += variance[i] / (100 ** 2)

        cumulative_std = np.sqrt(cumulative_variance)

        lower_bounds.append(
            current_price * np.exp(-1.96 * cumulative_std)
        )

        upper_bounds.append(
            current_price * np.exp(1.96 * cumulative_std)
        )

    # Future business dates
    last_date = pd.Timestamp(returns.index[-1])

    future_dates = pd.bdate_range(
        start=last_date + pd.Timedelta(days=1),
        periods=horizon
    )

    forecast_df = pd.DataFrame({
        "Forecast": forecast_prices,
        "Lower_Bound": lower_bounds,
        "Upper_Bound": upper_bounds
    }, index=future_dates)

    return forecast_df