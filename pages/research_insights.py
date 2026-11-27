import streamlit as st


def show():
    st.title("Research Insights")
    st.caption("Research Findings, Interpretation & Conclusions")

    st.divider()

    st.subheader("Key Research Findings")

    st.markdown("""
    - Financial returns exhibit characteristics inconsistent with a simple normal distribution.
    - Extreme return observations indicate the presence of fat tails.
    - Volatility clustering suggests that periods of high and low volatility tend to persist.
    - Student-t GARCH models provide a more suitable representation of heavy-tailed financial returns than Gaussian GARCH.
    - Market regimes exhibit different return and volatility characteristics.
    - Volatility forecasting performance varies across model specifications and evaluation metrics.
    """)

    st.divider()

    st.subheader("Simulation Interpretation")

    st.markdown("""
    ### Random Walk, Brownian Motion & GBM

    - Simulated price paths illustrate the uncertainty associated with market price evolution.
    - Brownian Motion and Geometric Brownian Motion provide mathematical frameworks for modelling stochastic price dynamics.
    - Monte Carlo simulations generate a range of possible terminal prices rather than a single predicted outcome.
    - Simulated distributions help visualize potential outcomes, but they do not capture all real-world market behaviour.
    - The simulations are theoretical illustrations and should not be interpreted as actual market forecasts.
    """)

    st.divider()

    st.subheader("Volatility Model Interpretation")

    st.markdown("""
    ### GARCH Models

    - Volatility clustering indicates that market risk changes over time rather than remaining constant.
    - GARCH models capture the persistence of volatility using information from past returns and past conditional variance.
    - Gaussian GARCH assumes normally distributed innovations, while Student-t GARCH accommodates heavier tails.
    - The comparison of AIC and BIC provides a basis for evaluating alternative volatility model specifications.
    - Volatility estimates represent changing market risk and are not predictions of future price direction.
    """)

    st.divider()

    st.subheader("Regime Detection Interpretation")

    st.markdown("""
    ### Hidden Markov Models (HMM)

    - Hidden Markov Models identify periods with different statistical return characteristics.
    - The detected regimes may differ in their average returns and volatility.
    - Transition probabilities describe the estimated likelihood of moving between regimes.
    - The three-state model allows a more granular representation of market behaviour than the two-state model.
    - Regime labels are statistical classifications and should not be interpreted as definitive economic states or trading signals.
    """)

    st.divider()

    st.subheader("Forecast Evaluation Interpretation")

    st.markdown("""
    ### Out-of-Sample Volatility Forecasting

    - Forecast performance is evaluated using Mean Squared Error (MSE), Mean Absolute Error (MAE), and Quasi-Likelihood (QLIKE).
    - Different models may perform differently depending on the evaluation metric.
    - A lower loss value indicates better forecasting performance under the corresponding metric.
    - Out-of-sample evaluation provides a more meaningful assessment of forecasting ability than in-sample model fit alone.
    - Volatility forecasts estimate future risk and should not be interpreted as directional price predictions.
    """)

    st.divider()

    st.subheader("Research Limitations")

    st.markdown("""
    - Historical market behaviour may not persist in future periods.
    - Statistical models rely on assumptions that may not fully capture real-world financial market complexity.
    - GARCH forecasts depend on the estimated model specification and available data.
    - Hidden Markov Model regimes are statistical estimates and may not correspond directly to identifiable economic events.
    - Forecast evaluation results depend on the selected sample, benchmark, forecast horizon, and loss function.
    - The analysis focuses on statistical modelling and risk behaviour rather than the development of a complete trading strategy.
    """)