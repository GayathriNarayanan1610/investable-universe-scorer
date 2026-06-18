from scorer.scoring import score_company, size_fit, tier


def test_size_fit_band():
    assert size_fit(60) == 1.0          # inside sweet spot
    assert size_fit(5) == 0.6           # too small
    assert size_fit(300) == 0.5         # too big
    assert size_fit(None) == 0.4        # unknown


def test_tier_thresholds():
    assert tier(80) == "A"
    assert tier(60) == "B"
    assert tier(40) == "C"


def test_on_thesis_beats_off_thesis():
    on = {"sector": "B2B SaaS", "country": "Germany", "revenue_est_eur_m": 60, "growth_pct": 30}
    off = {"sector": "Hardware", "country": "USA", "revenue_est_eur_m": 400, "growth_pct": 4}
    on_score, breakdown = score_company(on)
    off_score, _ = score_company(off)
    assert on_score > off_score
    assert on_score >= 75            # a clean fit should be Tier A
    assert set(breakdown) == {"sector_fit", "size_fit", "growth", "geo_fit"}
