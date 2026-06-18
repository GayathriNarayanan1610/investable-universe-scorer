"""Unsupervised segmentation of the universe (basic ML).

Clusters companies on size/growth/headcount so the team can say 'show me the
high-growth mid-size cluster'. Labels are derived from each cluster's centroid.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from .config import N_SEGMENTS

_FEATURES = ["revenue_est_eur_m", "growth_pct", "employees"]


def add_segments(df: pd.DataFrame) -> pd.DataFrame:
    feats = df[_FEATURES].fillna(df[_FEATURES].median(numeric_only=True))
    scaled = StandardScaler().fit_transform(feats)
    km = KMeans(n_clusters=min(N_SEGMENTS, len(df)), n_init=10, random_state=0)
    df = df.copy()
    df["segment_id"] = km.fit_predict(scaled)
    df["segment"] = df["segment_id"].map(_label_segments(df))
    return df


def _label_segments(df: pd.DataFrame) -> dict[int, str]:
    labels: dict[int, str] = {}
    for sid, grp in df.groupby("segment_id"):
        rev, growth = grp["revenue_est_eur_m"].median(), grp["growth_pct"].median()
        size = "Large" if rev >= 120 else ("Mid" if rev >= 30 else "Small")
        pace = "high-growth" if growth >= 25 else ("steady" if growth >= 12 else "slow")
        labels[sid] = f"{size} / {pace}"
    return labels
