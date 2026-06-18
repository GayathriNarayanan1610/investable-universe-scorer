"""Generate a deterministic, SYNTHETIC sample universe.

The data is fabricated for demo purposes (real PE target data is private). It is
generated deterministically so the dashboard and tests are reproducible. Replace
data/universe.csv with real, public-sourced data for a live build.
"""
from __future__ import annotations

import csv
import os
import random

COUNTRIES = ["UK", "Germany", "France", "Netherlands", "Sweden", "Spain", "Italy",
             "Denmark", "Finland", "Ireland", "Poland", "Switzerland", "USA"]
SECTORS = ["B2B SaaS", "Vertical SaaS", "IT Services", "Cybersecurity",
           "Fintech SaaS", "DevTools", "Data & Analytics", "Consumer App", "Hardware"]
PREFIX = ["Northstar", "Veritas", "Lumen", "Cobalt", "Helio", "Aether", "Orbital",
          "Cardinal", "Meridian", "Quanta", "Solis", "Verge", "Nimbus", "Forge",
          "Arbor", "Pelican", "Vantage", "Beacon", "Tessera", "Halcyon", "Atlas",
          "Cinder", "Drift", "Ember", "Fathom", "Granite", "Ibex", "Juniper",
          "Kestrel", "Lattice", "Marlin", "Nexa", "Onyx", "Pinnacle", "Quill",
          "Ridge", "Sable", "Talon", "Umbra", "Volta"]
SUFFIX = ["Systems", "Labs", "Software", "Technologies", "Cloud", "Analytics", "IO"]


def generate(path: str, n: int = 40) -> None:
    rng = random.Random(42)
    rows = []
    for i in range(n):
        name = f"{PREFIX[i % len(PREFIX)]} {rng.choice(SUFFIX)}"
        sector = rng.choices(SECTORS, weights=[5, 4, 4, 3, 3, 2, 3, 1, 1])[0]
        country = rng.choices(COUNTRIES, weights=[6, 6, 4, 4, 3, 3, 3, 2, 2, 2, 2, 2, 1])[0]
        revenue = round(rng.uniform(5, 250), 1)
        rows.append({
            "company": name,
            "country": country,
            "sector": sector,
            "employees": int(revenue * rng.uniform(4, 9)),
            "founded_year": rng.randint(2005, 2020),
            "revenue_est_eur_m": revenue,
            "growth_pct": round(rng.uniform(3, 55), 1),
            "website": f"https://{name.split()[0].lower()}.example.com",
        })
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "data", "universe.csv")
    generate(out)
    print(f"wrote {out}")
