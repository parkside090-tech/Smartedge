"""
Generates synthetic data for Synapse — an AI workplace copilot that cuts down
meeting overload, automates admin busywork, and surfaces what actually needs
attention — for an investor pitch dashboard.

Produces:
  - monthly_metrics.csv      : company-wide KPIs over 24 months
  - customers.csv            : per-customer (account) snapshot
  - segment_growth.csv       : MRR & logo growth by customer segment
  - time_saved_by_feature.csv: product usage / time-savings breakdown
  - testimonials.csv         : customer quotes for social proof
"""

import numpy as np
import pandas as pd
from datetime import datetime

rng = np.random.default_rng(42)

# ----------------------------------------------------------------------
# 1. MONTHLY COMPANY METRICS (last 24 months)
# ----------------------------------------------------------------------
months = pd.date_range(end=pd.Timestamp("2026-06-30"), periods=24, freq="ME")

# Logo (customer) growth - S-curve-ish with some noise
base_logos = np.round(18 * (1.19 ** np.arange(24)) + rng.normal(0, 2, 24)).astype(int)
base_logos = np.maximum.accumulate(np.round(base_logos * 0.001 + base_logos))  # smooth monotonic-ish
customers_total = np.round(np.linspace(22, 415, 24) + rng.normal(0, 6, 24)).astype(int)
customers_total = np.maximum.accumulate(customers_total)

# Seats (end users) - each customer avg ~45 seats, growing seat expansion over time
avg_seats_per_customer = np.linspace(32, 61, 24) + rng.normal(0, 1.5, 24)
total_seats = np.round(customers_total * avg_seats_per_customer).astype(int)

# New logo churn - improves over time as product matures
gross_churn_pct = np.clip(np.linspace(3.8, 1.4, 24) + rng.normal(0, 0.3, 24), 0.7, None)

# ARPA (avg revenue per account, monthly) grows with upsell motion
arpa = np.linspace(410, 890, 24) + rng.normal(0, 15, 24)

mrr = (customers_total * arpa).round(-2)
arr = (mrr * 12).round(-3)

nps = np.clip(np.round(np.linspace(31, 68, 24) + rng.normal(0, 3, 24)).astype(int), 0, 100)

# Product impact metrics
avg_hours_saved_per_user_week = np.clip(np.linspace(2.1, 5.4, 24) + rng.normal(0, 0.2, 24), 0, None)
meetings_reduced_pct = np.clip(np.linspace(9, 27, 24) + rng.normal(0, 1.5, 24), 0, 40)
emails_auto_triaged_millions = np.round(np.linspace(0.4, 14.8, 24) + rng.normal(0, 0.3, 24), 2).clip(min=0)

# Sales & marketing efficiency
cac = np.clip(np.linspace(5200, 3100, 24) + rng.normal(0, 250, 24), 1800, None).round(-1)
ltv = (arpa * 12 * np.linspace(2.1, 3.6, 24)).round(-1)  # avg customer lifetime ~ growing retention

monthly_metrics = pd.DataFrame({
    "month": months.strftime("%Y-%m"),
    "customers_total": customers_total,
    "total_seats": total_seats,
    "avg_seats_per_customer": avg_seats_per_customer.round(1),
    "gross_logo_churn_pct": gross_churn_pct.round(2),
    "arpa_monthly_usd": arpa.round(0),
    "mrr_usd": mrr,
    "arr_usd": arr,
    "nps": nps,
    "avg_hours_saved_per_user_week": avg_hours_saved_per_user_week.round(2),
    "meetings_reduced_pct": meetings_reduced_pct.round(1),
    "emails_auto_triaged_millions": emails_auto_triaged_millions,
    "cac_usd": cac,
    "ltv_usd": ltv,
})
monthly_metrics["ltv_cac_ratio"] = (monthly_metrics["ltv_usd"] / monthly_metrics["cac_usd"]).round(2)
monthly_metrics.to_csv("monthly_metrics.csv", index=False)

# ----------------------------------------------------------------------
# 2. CUSTOMER-LEVEL SNAPSHOT (current state, ~120 sample accounts)
# ----------------------------------------------------------------------
n_customers = 120
industries = ["Financial Services", "Technology", "Healthcare", "Retail & E-commerce",
              "Manufacturing", "Professional Services", "Media & Telecom", "Logistics"]
segments = ["SMB (1-200)", "Mid-Market (201-2000)", "Enterprise (2000+)"]
plans = ["Team", "Business", "Enterprise"]

segment_probs = [0.55, 0.33, 0.12]
seg_choice = rng.choice(segments, size=n_customers, p=segment_probs)

plan_map = {"SMB (1-200)": "Team", "Mid-Market (201-2000)": "Business", "Enterprise (2000+)": "Enterprise"}
plan_choice = [plan_map[s] for s in seg_choice]

seats = []
mrr_cust = []
for s in seg_choice:
    if s == "SMB (1-200)":
        st = rng.integers(8, 200)
        price = rng.uniform(14, 22)
    elif s == "Mid-Market (201-2000)":
        st = rng.integers(200, 2000)
        price = rng.uniform(11, 17)
    else:
        st = rng.integers(2000, 9000)
        price = rng.uniform(7, 12)
    seats.append(st)
    mrr_cust.append(round(st * price, 2))

signup_days_ago = rng.integers(15, 720, n_customers)
signup_dates = [(pd.Timestamp("2026-07-22") - pd.Timedelta(days=int(d))).strftime("%Y-%m-%d") for d in signup_days_ago]

health_score = np.clip(rng.normal(78, 14, n_customers), 20, 100).round(0)
engagement_dau_mau = np.clip(rng.normal(0.62, 0.15, n_customers), 0.1, 0.95).round(2)
hours_saved_week = np.clip(rng.normal(4.1, 1.3, n_customers), 0.5, 9).round(1)
renewal_likelihood = np.clip(rng.normal(0.86, 0.12, n_customers), 0.2, 0.99).round(2)

customers = pd.DataFrame({
    "customer_id": [f"C{1000+i}" for i in range(n_customers)],
    "company_name": [f"{a}{b}" for a, b in zip(
        rng.choice(["North", "Blue", "Summit", "Cedar", "River", "Vertex", "Atlas", "Harbor",
                    "Pioneer", "Meridian", "Bright", "Anchor", "Silver", "Union", "Crescent"], n_customers),
        rng.choice(["Bank", "Labs", "Health", "Retail Co", "Systems", "Group", "Partners",
                    "Logistics", "Media", "Technologies", "Capital", "Industries"], n_customers))],
    "industry": rng.choice(industries, n_customers),
    "segment": seg_choice,
    "plan": plan_choice,
    "seats": seats,
    "mrr_usd": mrr_cust,
    "signup_date": signup_dates,
    "health_score": health_score.astype(int),
    "dau_mau_engagement": engagement_dau_mau,
    "avg_hours_saved_per_user_week": hours_saved_week,
    "renewal_likelihood": renewal_likelihood,
})
customers.to_csv("customers.csv", index=False)

# ----------------------------------------------------------------------
# 3. SEGMENT GROWTH (MRR & logos by segment over 24 months)
# ----------------------------------------------------------------------
rows = []
smb_mrr0, mm_mrr0, ent_mrr0 = 4200, 3800, 1200
smb_logo0, mm_logo0, ent_logo0 = 16, 5, 1
for i, m in enumerate(months.strftime("%Y-%m")):
    smb_mrr = smb_mrr0 * (1.075 ** i) + rng.normal(0, 300)
    mm_mrr = mm_mrr0 * (1.11 ** i) + rng.normal(0, 400)
    ent_mrr = ent_mrr0 * (1.16 ** i) + rng.normal(0, 350)
    smb_logo = smb_logo0 * (1.085 ** i)
    mm_logo = mm_logo0 * (1.10 ** i)
    ent_logo = ent_logo0 * (1.13 ** i)
    rows.append(["SMB (1-200)", m, round(max(smb_mrr, 0), 0), round(smb_logo)])
    rows.append(["Mid-Market (201-2000)", m, round(max(mm_mrr, 0), 0), round(mm_logo)])
    rows.append(["Enterprise (2000+)", m, round(max(ent_mrr, 0), 0), round(ent_logo)])

segment_growth = pd.DataFrame(rows, columns=["segment", "month", "mrr_usd", "logos"])
segment_growth.to_csv("segment_growth.csv", index=False)

# ----------------------------------------------------------------------
# 4. TIME SAVED BY FEATURE (product usage impact breakdown)
# ----------------------------------------------------------------------
time_saved_by_feature = pd.DataFrame({
    "feature": [
        "AI Meeting Summaries & Action Items",
        "Smart Meeting Scheduling (conflict-free)",
        "Email Triage & Auto-Draft Replies",
        "Automated Status Reporting",
        "Cross-tool Task Sync (Slack/Jira/Email)",
        "No-Meeting Focus Blocks (AI-recommended)",
        "Expense & Admin Form Automation",
    ],
    "avg_minutes_saved_per_user_per_week": [92, 61, 74, 48, 39, 55, 28],
    "adoption_rate_pct": [88, 79, 91, 63, 71, 58, 44],
})
time_saved_by_feature.to_csv("time_saved_by_feature.csv", index=False)

# ----------------------------------------------------------------------
# 5. TESTIMONIALS
# ----------------------------------------------------------------------
testimonials = pd.DataFrame([
    {"company": "Meridian Capital", "role": "VP of Operations", "segment": "Enterprise (2000+)",
     "quote": "Synapse gave our managers back a full workday every month by killing status-update meetings.",
     "hours_saved_week": 6.2, "nps_score": 9},
    {"company": "Cedar Health Systems", "role": "Director of People Ops", "segment": "Mid-Market (201-2000)",
     "quote": "Our teams finally trust their calendars again. Meeting load dropped noticeably in the first quarter.",
     "hours_saved_week": 4.8, "nps_score": 10},
    {"company": "Atlas Logistics", "role": "COO", "segment": "Enterprise (2000+)",
     "quote": "Rollout took two weeks and adoption was almost immediate because it just removes busywork.",
     "hours_saved_week": 5.5, "nps_score": 9},
    {"company": "Bright Partners", "role": "Head of Product", "segment": "SMB (1-200)",
     "quote": "It's the rare tool where the whole team actually asked to keep using it after the trial.",
     "hours_saved_week": 3.9, "nps_score": 10},
])
testimonials.to_csv("testimonials.csv", index=False)

print("Generated files:")
for f in ["monthly_metrics.csv", "customers.csv", "segment_growth.csv",
          "time_saved_by_feature.csv", "testimonials.csv"]:
    df = pd.read_csv(f)
    print(f"  {f}: {df.shape}")
