import streamlit as st
import pandas as pd
import plotly.express as px

from data_loader import load_market_data, get_available_assets

def show():
    st.title("🌐 Market Explorer")
    st.caption("Comparative analysis across financial instruments")
    st.divider()

    st.subheader("Instrument Selection")

    selected_assets = st.multiselect(
        "Choose instruments to compare",
        options=get_available_assets(),
        default=["NIFTY 50", "Bank NIFTY"],
        help="Select two or more instruments for comparative analysis."
    )

    st.write("**Selected instruments:**", ", ".join(selected_assets) if selected_assets else "None selected")

    # -----------------------------
    # NORMALIZED PRICE COMPARISON
    # -----------------------------
    if len(selected_assets) >= 2:

        comparison_data = []

        for instrument in selected_assets:
            asset_df = load_market_data(instrument)

            asset_df["Price"] = asset_df["Adj_Close"] if "Adj_Close" in asset_df.columns else asset_df["Close"]

            asset_df = asset_df.dropna(subset=["Date", "Price"])
            asset_df = asset_df[["Date", "Price"]].copy()

            asset_df["Instrument"] = instrument
            comparison_data.append(asset_df)

        # Find the common date range across selected instruments
        common_start = max(data["Date"].min() for data in comparison_data)
        common_end = min(data["Date"].max() for data in comparison_data)

        st.subheader("Normalized Performance Comparison")
        st.caption("All selected instruments rebased to 100 at the beginning of their common sample.")

        normalized_frames = []

        for data in comparison_data:
            data = data[
                (data["Date"] >= common_start) &
                (data["Date"] <= common_end)
            ].copy()

            if not data.empty:
                base_price = data["Price"].iloc[0]
                data["Normalized Price"] = (data["Price"] / base_price) * 100
                normalized_frames.append(data)

        if normalized_frames:
            combined_data = pd.concat(normalized_frames, ignore_index=True)

            fig_comparison = px.line(
                combined_data,
                x="Date",
                y="Normalized Price",
                color="Instrument",
                title="Relative Performance (Base = 100)"
            )

            fig_comparison.update_layout(
                template="plotly_dark",
                height=500,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(
                    family="Inter, sans-serif",
                    size=15,
                    color="#C9D4E5"
                ),
                title=dict(
                    font=dict(size=20, color="#EAF2FF"),
                    x=0.02
                ),
                xaxis=dict(
                    title=dict(text="Date", font=dict(size=16, color="#AAB8CC")),
                    tickfont=dict(size=13, color="#8FA1BA"),
                    gridcolor="rgba(148,163,184,0.10)"
                ),
                yaxis=dict(
                    title=dict(text="Normalized Value", font=dict(size=16, color="#AAB8CC")),
                    tickfont=dict(size=13, color="#8FA1BA"),
                    gridcolor="rgba(148,163,184,0.10)"
                ),
                legend=dict(
                    title="Instrument",
                    font=dict(size=13, color="#C9D4E5")
                ),
                hovermode="x unified",
                margin=dict(l=20, r=20, t=60, b=20)
            )

            fig_comparison.update_yaxes(title="Normalized Value")
            st.plotly_chart(fig_comparison, width="stretch", config={"displayModeBar": True})

        else:
            st.warning("No overlapping data available for the selected instruments.")

    elif len(selected_assets) == 1:
        st.warning("Select at least two instruments to compare.")

    else:
        st.info("Select instruments above to begin comparison.")

    # -----------------------------
    # DAILY RETURN DISTRIBUTION
    # -----------------------------
    if len(selected_assets) >= 2:

        return_frames = []

        for instrument in selected_assets:
            asset_df = load_market_data(instrument)

            asset_df = asset_df.dropna(subset=["Date", "Log_Return"]).copy()

            asset_df = asset_df[
                (asset_df["Date"] >= common_start) &
                (asset_df["Date"] <= common_end)
            ]

            asset_df = asset_df[["Date", "Log_Return"]].copy()
            asset_df["Instrument"] = instrument

            return_frames.append(asset_df)

        if return_frames:
            returns_comparison = pd.concat(
                return_frames,
                ignore_index=True
            )

            st.subheader("Daily Return Distribution")

            fig_box = px.box(
                returns_comparison,
                x="Instrument",
                y="Log_Return",
                color="Instrument",
                title="Daily Log Return Distribution",
                points="outliers"
            )

            fig_box.update_layout(
                template="plotly_dark",
                height=450,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(
                    family="Inter, sans-serif",
                    size=15,
                    color="#C9D4E5"
                ),
                title=dict(
                    font=dict(size=20, color="#EAF2FF"),
                    x=0.02
                ),
                xaxis=dict(
                    title=dict(text="Instrument", font=dict(size=16, color="#AAB8CC")),
                    tickfont=dict(size=13, color="#8FA1BA"),
                    gridcolor="rgba(148,163,184,0.10)"
                ),
                yaxis=dict(
                    title=dict(text="Daily Log Return", font=dict(size=16, color="#AAB8CC")),
                    tickfont=dict(size=13, color="#8FA1BA"),
                    gridcolor="rgba(148,163,184,0.10)"
                ),
                hovermode="x unified",
                showlegend=False,
                margin=dict(l=20, r=20, t=60, b=20)
            )

            fig_box.update_yaxes(title="Daily Log Return")

            st.plotly_chart(fig_box, width="stretch", config={"displayModeBar": True})
    # -----------------------------
    # RETURN CORRELATION HEATMAP
    # -----------------------------
    if len(selected_assets) >= 2:

        correlation_frames = []

        for instrument in selected_assets:
            asset_df = load_market_data(instrument)

            asset_df = asset_df.dropna(
                subset=["Date", "Log_Return"]
            ).copy()

            asset_df = asset_df[
                (asset_df["Date"] >= common_start) &
                (asset_df["Date"] <= common_end)
            ]

            correlation_frames.append(
                asset_df[["Date", "Log_Return"]].rename(
                    columns={"Log_Return": instrument}
                )
            )

        # Align returns by date
        correlation_data = correlation_frames[0]

        for frame in correlation_frames[1:]:
            correlation_data = correlation_data.merge(
                frame,
                on="Date",
                how="inner"
            )

        correlation_data = correlation_data.dropna()

        # Calculate Pearson correlation
        correlation_matrix = correlation_data[
            selected_assets
        ].corr()

        st.subheader("Return Correlation Matrix")
        st.caption(
            "Pearson correlation of daily log returns over the common sample."
        )

        fig_corr = px.imshow(
            correlation_matrix,
            text_auto=".2f",
            color_continuous_scale="RdBu",
            range_color=[-1, 1],
            aspect="auto",
            title="Daily Return Correlation"
        )

        fig_corr.update_layout(
            template="plotly_dark",
            height=500,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(
                family="Inter, sans-serif",
                size=15,
                color="#C9D4E5"
            ),
            title=dict(
                font=dict(size=20, color="#EAF2FF"),
                x=0.02
            ),
            xaxis=dict(
                tickfont=dict(size=13, color="#8FA1BA"),
                gridcolor="rgba(148,163,184,0.10)"
            ),
            yaxis=dict(
                tickfont=dict(size=13, color="#8FA1BA"),
                gridcolor="rgba(148,163,184,0.10)"
            ),
            coloraxis_colorbar=dict(
                title=dict(text="Correlation", font=dict(size=15, color="#AAB8CC")),
                tickfont=dict(size=13, color="#8FA1BA")
            ),
            margin=dict(l=20, r=20, t=60, b=20)
        )

        st.plotly_chart(fig_corr, width="stretch", config={"displayModeBar": True})

        # -----------------------------
        # RESEARCH INTERPRETATION
        # -----------------------------
        st.subheader("Research Interpretation")

        corr_pairs = []

        for i in range(len(selected_assets)):
            for j in range(i + 1, len(selected_assets)):
                corr_value = correlation_matrix.iloc[i, j]

                corr_pairs.append({
                    "Asset 1": selected_assets[i],
                    "Asset 2": selected_assets[j],
                    "Correlation": corr_value
                })

        if corr_pairs:
            pair_df = pd.DataFrame(corr_pairs)

            avg_corr = pair_df["Correlation"].mean()

            strongest_pair = pair_df.loc[
                pair_df["Correlation"].idxmax()
            ]

            weakest_pair = pair_df.loc[
                pair_df["Correlation"].idxmin()
            ]

            # Cleaner metrics for 2 assets vs multiple assets

            if len(selected_assets) == 2:
                metric1, metric2 = st.columns(2)

                metric1.metric(
                    "Average Pairwise Correlation",
                    f"{avg_corr:.2f}"
                )

                metric2.metric(
                    "Pair Correlation",
                    f"{strongest_pair['Correlation']:.2f}"
                )

                st.caption(
                    f"{strongest_pair['Asset 1']} ↔ "
                    f"{strongest_pair['Asset 2']}"
                )

            else:
                metric1, metric2, metric3 = st.columns(3)

                metric1.metric(
                    "Average Pairwise Correlation",
                    f"{avg_corr:.2f}"
                )

                metric2.metric(
                    "Highest Correlation",
                    f"{strongest_pair['Correlation']:.2f}"
                )

                metric3.metric(
                    "Lowest Correlation",
                    f"{weakest_pair['Correlation']:.2f}"
                )

                st.caption(
                    f"Highest: {strongest_pair['Asset 1']} ↔ "
                    f"{strongest_pair['Asset 2']} | "
                    f"Lowest: {weakest_pair['Asset 1']} ↔ "
                    f"{weakest_pair['Asset 2']}"
                )
            st.markdown("**Interpretation**")

            if avg_corr >= 0.70:
                st.write(
                    "The selected instruments exhibit strong average positive "
                    "co-movement over the examined sample. Combining these "
                    "assets may provide limited diversification benefits "
                    "against common market movements."
                )
            elif avg_corr >= 0.30:
                st.write(
                    "The selected instruments exhibit moderate average "
                    "positive co-movement. Their diversification potential "
                    "may depend on the strength and stability of these "
                    "relationships across market conditions."
                )
            elif avg_corr > -0.30:
                st.write(
                    "The selected instruments exhibit relatively weak "
                    "average linear co-movement. This may provide "
                    "diversification potential, although correlation "
                    "alone is not sufficient to evaluate portfolio risk."
                )
            else:
                st.write(
                    "The selected instruments exhibit negative average "
                    "linear co-movement over this sample. This relationship "
                    "may offer diversification benefits, but its stability "
                    "should be assessed over time."
                )

            st.caption(
                "Correlation is sample-dependent, measures linear association, "
                "and does not establish causality or guarantee future "
                "diversification benefits."
            )

    return