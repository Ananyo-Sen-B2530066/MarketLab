import numpy as np
import pandas as pd


def simulate_brownian_motion(n_steps=252, n_paths=10):
    dt = 1 / 252

    rng = np.random.default_rng(42)

    random_shocks = rng.normal(
        0,
        np.sqrt(dt),
        size=(n_steps, n_paths)
    )

    brownian_paths = np.cumsum(random_shocks, axis=0)

    brownian_paths = np.vstack([
        np.zeros(n_paths),
        brownian_paths
    ])

    time = np.linspace(0, n_steps / 252, n_steps + 1)

    return pd.DataFrame(
        brownian_paths,
        index=time
    )

def simulate_gbm(
    n_steps=252,
    n_paths=10,
    initial_price=100,
    mu=0.10,
    sigma=0.20
):
    dt = 1 / 252
    rng = np.random.default_rng(42)

    random_shocks = rng.normal(
        0,
        1,
        size=(n_steps, n_paths)
    )

    brownian = np.cumsum(
        random_shocks * np.sqrt(dt),
        axis=0
    )

    brownian = np.vstack([
        np.zeros(n_paths),
        brownian
    ])

    time = np.linspace(0, n_steps / 252, n_steps + 1)

    prices = initial_price * np.exp(
        (mu - 0.5 * sigma**2) * time[:, None]
        + sigma * brownian
    )

    return pd.DataFrame(
        prices,
        index=time
    )

