"""Pure scoring logic — no I/O, so it is directly unit-testable.

Each company gets a 0-100 thesis-fit score AND a breakdown of how it got there
(the breakdown powers the 'why this score?' explainability in the dashboard).
"""
from __future__ import annotations

from .config import (
    EUROPE,
    SIZE_SWEET_SPOT,
    TARGET_SECTORS,
    TIER_A_MIN,
    TIER_B_MIN,
    WEIGHTS,
)


def size_fit(revenue_est_eur_m: float | None) -> float:
    """1.0 inside the EV-proxy sweet spot, tapering outside it."""
    if revenue_est_eur_m is None:
        return 0.4
    low, high = SIZE_SWEET_SPOT
    if low <= revenue_est_eur_m <= high:
        return 1.0
    if revenue_est_eur_m < low:
        return 0.6  # too small but could grow in
    return 0.5      # above the band — bigger cheque / different strategy


def score_company(row: dict) -> tuple[float, dict]:
    parts = {
        "sector_fit": 1.0 if row.get("sector") in TARGET_SECTORS else 0.3,
        "size_fit": size_fit(row.get("revenue_est_eur_m")),
        "growth": min(max((row.get("growth_pct") or 0) / 30.0, 0.0), 1.0),
        "geo_fit": 1.0 if row.get("country") in EUROPE else 0.0,
    }
    total = round(sum(WEIGHTS[k] * v for k, v in parts.items()) * 100, 1)
    breakdown = {k: round(v, 3) for k, v in parts.items()}
    return total, breakdown


def tier(score: float) -> str:
    if score >= TIER_A_MIN:
        return "A"
    if score >= TIER_B_MIN:
        return "B"
    return "C"
