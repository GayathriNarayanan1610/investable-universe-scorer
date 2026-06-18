"""ETL + scoring pipeline: universe.csv -> scored.csv."""
from __future__ import annotations

import json
import os

import pandas as pd

from .config import EUROPE
from .scoring import score_company, tier
from .segment import add_segments

HERE = os.path.dirname(__file__)
DEFAULT_IN = os.path.join(HERE, "data", "universe.csv")
DEFAULT_OUT = os.path.join(HERE, "data", "scored.csv")


def normalise(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["country"] = df["country"].str.strip()
    df["sector"] = df["sector"].str.strip()
    # Fill missing growth with the sector median (a simple, defensible imputation).
    df["growth_pct"] = df.groupby("sector")["growth_pct"].transform(
        lambda s: s.fillna(s.median())
    )
    df["in_europe"] = df["country"].isin(EUROPE)
    return df


def run(in_path: str = DEFAULT_IN, out_path: str = DEFAULT_OUT) -> pd.DataFrame:
    df = normalise(pd.read_csv(in_path))
    scores, breakdowns = [], []
    for _, row in df.iterrows():
        s, b = score_company(row.to_dict())
        scores.append(s)
        breakdowns.append(json.dumps(b))
    df["score"] = scores
    df["tier"] = [tier(s) for s in scores]
    df["score_breakdown"] = breakdowns
    df = add_segments(df)
    df = df.sort_values("score", ascending=False).reset_index(drop=True)
    df.to_csv(out_path, index=False)
    return df


if __name__ == "__main__":
    out = run()
    print(out[["company", "country", "sector", "revenue_est_eur_m", "growth_pct", "tier", "score"]].head(10).to_string(index=False))
    print(f"\nwrote {DEFAULT_OUT}  ({len(out)} companies)")
