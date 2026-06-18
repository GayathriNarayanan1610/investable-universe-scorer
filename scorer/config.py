"""Thesis configuration — the rubric the whole tool scores against.

Editing these weights/criteria is how you tune the investment thesis. Keeping it
here (not buried in code) is deliberate: the thesis is a product decision.
"""
from __future__ import annotations

# Volpi-style thesis: European lower-mid market B2B software / IT services,
# profitable & growing, EV ~EUR 50-200m (proxied by revenue, since EV is private).
TARGET_SECTORS = {
    "B2B SaaS", "Vertical SaaS", "IT Services", "Cybersecurity",
    "Fintech SaaS", "DevTools", "Data & Analytics",
}

EUROPE = {
    "UK", "Germany", "France", "Netherlands", "Sweden", "Spain", "Italy",
    "Denmark", "Finland", "Ireland", "Belgium", "Norway", "Switzerland",
    "Austria", "Poland", "Portugal",
}

# Weights must sum to 1.0
WEIGHTS = {
    "sector_fit": 0.35,
    "size_fit": 0.30,
    "growth": 0.20,
    "geo_fit": 0.15,
}

# Revenue (EUR m) band that proxies the EV 50-200m sweet spot.
SIZE_SWEET_SPOT = (20.0, 120.0)

TIER_A_MIN = 75.0
TIER_B_MIN = 55.0

N_SEGMENTS = 4
