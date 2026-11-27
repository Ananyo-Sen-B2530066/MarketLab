from scipy import stats
from statsmodels.stats.diagnostic import acorr_ljungbox


def run_normality_tests(returns):
    returns = returns.dropna()

    jb_stat, jb_p = stats.jarque_bera(returns)
    dagostino_stat, dagostino_p = stats.normaltest(returns)

    return {
        "jarque_bera_stat": jb_stat,
        "jarque_bera_pvalue": jb_p,
        "dagostino_stat": dagostino_stat,
        "dagostino_pvalue": dagostino_p
    }

def run_ljung_box_tests(returns, lags=(10, 20)):
    returns = returns.dropna()

    lb_returns = acorr_ljungbox(
        returns,
        lags=list(lags),
        return_df=True
    )

    lb_squared = acorr_ljungbox(
        returns ** 2,
        lags=list(lags),
        return_df=True
    )

    return {
        "returns": lb_returns,
        "squared_returns": lb_squared
    }