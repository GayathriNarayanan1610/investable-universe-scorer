"""Streamlit dashboard for the Investable Universe Scorer.

    streamlit run app.py

Lets the deal team filter the scored universe by sector / country / score,
inspect why any company scored as it did, and export a shortlist.
"""
from __future__ import annotations

import json
import os

import pandas as pd
import streamlit as st

from scorer.pipeline import DEFAULT_OUT, run

st.set_page_config(page_title="Investable Universe Scorer", layout="wide")


@st.cache_data
def load() -> pd.DataFrame:
    if not os.path.exists(DEFAULT_OUT):
        return run()
    return pd.read_csv(DEFAULT_OUT)


df = load()

st.title("Investable Universe — Origination Scorer")
st.caption("Ranked, filterable shortlist of European B2B software targets, scored against the investment thesis. "
           "Data is synthetic for demo.")

c1, c2, c3 = st.columns(3)
sectors = c1.multiselect("Sector", sorted(df["sector"].unique()))
countries = c2.multiselect("Country", sorted(df["country"].unique()))
min_score = c3.slider("Min thesis score", 0, 100, 60)

view = df[df["score"] >= min_score]
if sectors:
    view = view[view["sector"].isin(sectors)]
if countries:
    view = view[view["country"].isin(countries)]
view = view.sort_values("score", ascending=False)

m1, m2, m3 = st.columns(3)
m1.metric("Companies shown", len(view))
m2.metric("Tier A", int((view["tier"] == "A").sum()))
m3.metric("Median score", round(view["score"].median(), 1) if len(view) else 0)

st.dataframe(
    view[["company", "country", "sector", "revenue_est_eur_m", "growth_pct", "segment", "tier", "score"]],
    use_container_width=True, hide_index=True,
)

st.download_button("Export shortlist (CSV)", view.to_csv(index=False), "shortlist.csv", "text/csv")

with st.expander("Why did a company score this way?"):
    if len(view):
        pick = st.selectbox("Company", view["company"])
        row = view[view["company"] == pick].iloc[0]
        st.json(json.loads(row["score_breakdown"]))
        st.caption("Weights: sector 35% / size 30% / growth 20% / geography 15%. "
                   "Size uses revenue as a proxy for the EV 50-200m band (EV is private).")
