# Investable Universe Scorer

> Turns a raw list of companies into a ranked, filterable shortlist of investment
> targets, scored against the firm's thesis - so the deal team spends time on the
> right names, not on triage.

## Demo
`streamlit run app.py` → filter by sector / country / score, see *why* each company
scores as it does, and export a shortlist. 

<img width="1211" height="622" alt="image" src="https://github.com/user-attachments/assets/41da6dcf-5c93-4bae-af13-d974121d5bae" />

<img width="1353" height="736" alt="image" src="https://github.com/user-attachments/assets/5e7f9fbb-a743-49ba-b323-db7c8d1ffb25" />

<img width="1857" height="797" alt="image" src="https://github.com/user-attachments/assets/9fcd6c87-0457-4b2c-bc0b-26be0f921d40" />

## How the team would use it
Origination starts the week here: sort the universe by thesis-fit, filter to Tier A
B2B-software targets in the EV sweet spot, and export the shortlist to work.

## What it does
Loads a company universe, normalises it, scores each company 0–100 against a weighted
thesis rubric (sector fit, size fit, growth, geography), assigns an A/B/C tier,
clusters the universe into segments (KMeans), and serves it in a dashboard.

## How it works
Rubric weights live in `scorer/config.py` (thesis = a product decision, not buried in
code). `scorer/scoring.py` is pure and unit-tested. Size uses **revenue as a proxy**
for the EV €50–200m band, since EV is private — a limitation stated on purpose.

## Run it
```bash
pip install -r requirements.txt
python -m scorer.seed_data        # generate the synthetic sample universe
python -m scorer.pipeline         # -> scorer/data/scored.csv
streamlit run app.py
pytest -q                         # scoring logic
```
Data is **synthetic** for demo; drop in real public-sourced data for a live build.

## Built with
Python · pandas · scikit-learn (KMeans) · Streamlit
