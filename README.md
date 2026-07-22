# Synapse — Investor Pitch Dashboard

A Streamlit dashboard pitching **Synapse**, a fictional AI workplace copilot
that cuts meeting overload and admin busywork for corporate teams. Built for
rehearsing an investor pitch with realistic (synthetic) traction data.

## What's included

- `app.py` — the dashboard (6 sections: Overview, Traction & Growth, Product
  Impact, Unit Economics, Customers & Proof, Market & The Ask)
- `generate_data.py` — regenerates all synthetic datasets from scratch
- `monthly_metrics.csv` — 24 months of company-wide KPIs (ARR, MRR, churn, NPS, CAC/LTV, product usage)
- `customers.csv` — 120 sample customer accounts with segment, plan, health score, engagement
- `segment_growth.csv` — MRR & logo growth split by SMB / Mid-Market / Enterprise
- `time_saved_by_feature.csv` — per-feature time-savings & adoption data
- `testimonials.csv` — customer quotes for social proof

## Run it

```bash
pip install streamlit plotly pandas
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`).

## Customize it for your own product

1. Edit `generate_data.py` — swap the product name, feature list, and growth
   assumptions (starting logos, growth rates, ARPA, etc.) to match your real
   numbers or a story you want to model. Re-run it to regenerate the CSVs.
2. Edit the hero copy, "Why now," and "The Ask" sections directly in `app.py`
   — search for the text blocks under `# HERO / OVERVIEW` and `# MARKET & THE ASK`.
3. Swap in your **real data**: replace the CSVs with your actual metrics
   using the same column names, and the dashboard will render them as-is.
4. Colors and fonts are defined once at the top of `app.py` under
   `DESIGN TOKENS` — change `GOLD`, `TEAL`, `VIOLET`, `CORAL` and the Google
   Fonts import to match your brand.

## Notes

- All data is synthetic and clearly generated for demonstration — replace
  with real numbers before presenting to actual investors.
- The dashboard is read-only / presentation-oriented; the sidebar filters
  (date window, segment, industry) are for exploring the story live during
  a pitch, not for editing data.
