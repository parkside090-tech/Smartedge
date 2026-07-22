"""
Synapse — Investor Pitch Dashboard
An AI workplace copilot that eliminates meeting overload and admin busywork.
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# ----------------------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="Synapse — Investor Overview",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------
# DESIGN TOKENS
# ----------------------------------------------------------------------
BG          = "#11131A"   # deep charcoal-navy
SURFACE     = "#1A1D28"   # card surface
SURFACE_2   = "#20232F"   # slightly lighter surface (hover/alt)
BORDER      = "#2B2F3D"
TEXT        = "#EDEEF3"
TEXT_MUTED  = "#8D93A6"
GOLD        = "#E8A33D"   # primary accent — reclaimed time / focus
TEAL        = "#4FD1C5"   # secondary accent — growth / product
CORAL       = "#E8615C"   # tertiary — churn / risk / attention
VIOLET      = "#8B7FE8"   # quaternary — enterprise segment

CHART_COLORWAY = [GOLD, TEAL, VIOLET, CORAL, "#5B9BD5", "#9FD65C"]

st.markdown(f"""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">

<style>
    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    .stApp {{
        background-color: {BG};
        color: {TEXT};
    }}
    h1, h2, h3, .display-font {{
        font-family: 'Space Grotesk', sans-serif !important;
        color: {TEXT} !important;
        letter-spacing: -0.02em;
    }}
    section[data-testid="stSidebar"] {{
        background-color: {SURFACE};
        border-right: 1px solid {BORDER};
    }}
    section[data-testid="stSidebar"] * {{
        color: {TEXT} !important;
    }}
    /* KPI card */
    .kpi-card {{
        background: {SURFACE};
        border: 1px solid {BORDER};
        border-radius: 14px;
        padding: 22px 22px 18px 22px;
        height: 100%;
    }}
    .kpi-label {{
        font-size: 12.5px;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: {TEXT_MUTED};
        font-weight: 600;
        margin-bottom: 10px;
    }}
    .kpi-value {{
        font-family: 'Space Grotesk', sans-serif;
        font-size: 34px;
        font-weight: 700;
        color: {TEXT};
        line-height: 1.1;
    }}
    .kpi-delta {{
        font-size: 13px;
        margin-top: 8px;
        font-weight: 600;
    }}
    .kpi-delta.up {{ color: {TEAL}; }}
    .kpi-delta.down {{ color: {CORAL}; }}
    .kpi-sub {{ color: {TEXT_MUTED}; font-size: 12.5px; margin-top: 2px;}}

    /* Section eyebrow labels — used because content is genuinely staged (pitch flow) */
    .eyebrow {{
        font-family: 'Space Grotesk', sans-serif;
        color: {GOLD};
        font-size: 13px;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        font-weight: 600;
        margin-bottom: 4px;
    }}
    .section-title {{
        font-size: 26px;
        font-weight: 700;
        margin-bottom: 2px;
    }}
    .section-sub {{
        color: {TEXT_MUTED};
        font-size: 14.5px;
        margin-bottom: 18px;
        max-width: 780px;
    }}
    hr {{
        border-color: {BORDER} !important;
        margin: 34px 0 26px 0;
    }}
    .quote-card {{
        background: {SURFACE};
        border: 1px solid {BORDER};
        border-left: 3px solid {GOLD};
        border-radius: 10px;
        padding: 20px 22px;
        height: 100%;
    }}
    .quote-text {{
        font-size: 15px;
        color: {TEXT};
        font-style: italic;
        line-height: 1.5;
        margin-bottom: 14px;
    }}
    .quote-attr {{
        font-size: 13px;
        color: {GOLD};
        font-weight: 600;
    }}
    .quote-role {{
        font-size: 12.5px;
        color: {TEXT_MUTED};
    }}
    .pill {{
        display: inline-block;
        background: {SURFACE_2};
        border: 1px solid {BORDER};
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 12px;
        color: {TEXT_MUTED};
        margin-right: 6px;
    }}
    .hero-wrap {{
        padding: 6px 0 8px 0;
    }}
    .hero-tagline {{
        font-size: 17px;
        color: {TEXT_MUTED};
        max-width: 640px;
        margin-top: 6px;
    }}
    div[data-testid="stMetricValue"] {{
        color: {TEXT};
    }}
    .stDataFrame {{
        border: 1px solid {BORDER};
        border-radius: 10px;
    }}
    #MainMenu, footer {{visibility: hidden;}}
</style>
""", unsafe_allow_html=True)

px.defaults.template = "plotly_dark"
px.defaults.color_discrete_sequence = CHART_COLORWAY


def style_fig(fig, height=380, showlegend=True, legend_top=True):
    fig.update_layout(
        paper_bgcolor=SURFACE,
        plot_bgcolor=SURFACE,
        font=dict(family="Inter", color=TEXT_MUTED, size=12.5),
        height=height,
        margin=dict(l=10, r=10, t=40 if legend_top else 10, b=10),
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0,
            bgcolor="rgba(0,0,0,0)"
        ) if legend_top else dict(bgcolor="rgba(0,0,0,0)"),
        showlegend=showlegend,
        hoverlabel=dict(bgcolor=SURFACE_2, font_color=TEXT, bordercolor=BORDER),
    )
    fig.update_xaxes(gridcolor=BORDER, zerolinecolor=BORDER, color=TEXT_MUTED)
    fig.update_yaxes(gridcolor=BORDER, zerolinecolor=BORDER, color=TEXT_MUTED)
    return fig


def kpi_card(label, value, delta=None, sub=None, delta_up=True):
    delta_html = ""
    if delta:
        cls = "up" if delta_up else "down"
        arrow = "▲" if delta_up else "▼"
        delta_html = f'<div class="kpi-delta {cls}">{arrow} {delta}</div>'
    sub_html = f'<div class="kpi-sub">{sub}</div>' if sub else ""
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        {delta_html}
        {sub_html}
    </div>
    """, unsafe_allow_html=True)


def section_header(eyebrow, title, sub):
    st.markdown(f"""
    <div class="eyebrow">{eyebrow}</div>
    <div class="section-title">{title}</div>
    <div class="section-sub">{sub}</div>
    """, unsafe_allow_html=True)


# ----------------------------------------------------------------------
# DATA
# ----------------------------------------------------------------------
@st.cache_data
def load_data():
    mm = pd.read_csv("monthly_metrics.csv")
    cust = pd.read_csv("customers.csv")
    seg = pd.read_csv("segment_growth.csv")
    feat = pd.read_csv("time_saved_by_feature.csv")
    test = pd.read_csv("testimonials.csv")
    mm["month_dt"] = pd.to_datetime(mm["month"])
    seg["month_dt"] = pd.to_datetime(seg["month"])
    return mm, cust, seg, feat, test

mm, cust, seg, feat, test = load_data()
latest = mm.iloc[-1]
prev = mm.iloc[-2]
first = mm.iloc[0]

def pct_change(a, b):
    return (a - b) / b * 100

# ----------------------------------------------------------------------
# SIDEBAR
# ----------------------------------------------------------------------
with st.sidebar:
    st.markdown(f"""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:2px;">
        <div style="width:34px;height:34px;border-radius:9px;background:linear-gradient(135deg,{GOLD},{TEAL});
             display:flex;align-items:center;justify-content:center;font-weight:700;color:{BG};font-family:'Space Grotesk',sans-serif;">S</div>
        <div style="font-family:'Space Grotesk',sans-serif;font-size:19px;font-weight:700;">Synapse</div>
    </div>
    <div style="color:{TEXT_MUTED};font-size:12.5px;margin-bottom:22px;">Investor Overview · Series A</div>
    """, unsafe_allow_html=True)

    section = st.radio(
        "Navigate",
        ["Overview", "Traction & Growth", "Product Impact", "Unit Economics",
         "Customers & Proof", "Market & The Ask"],
        label_visibility="collapsed",
    )

    st.markdown("<hr style='margin:20px 0;'>", unsafe_allow_html=True)
    st.markdown(f"<div style='font-size:12px;color:{TEXT_MUTED};'>DATA WINDOW</div>", unsafe_allow_html=True)
    date_range = st.select_slider(
        "Trailing months",
        options=[6, 12, 18, 24],
        value=24,
        label_visibility="collapsed",
    )
    st.markdown(f"<div style='font-size:11.5px;color:{TEXT_MUTED};margin-top:16px;'>Synthetic demo data generated for "
                f"pitch-deck rehearsal purposes.</div>", unsafe_allow_html=True)

mm_f = mm.tail(date_range).reset_index(drop=True)
seg_f = seg[seg["month"].isin(mm_f["month"])]

# ========================================================================
# HERO / OVERVIEW
# ========================================================================
if section == "Overview":
    st.markdown('<div class="hero-wrap">', unsafe_allow_html=True)
    c1, c2 = st.columns([2.1, 1])
    with c1:
        st.markdown(f"""
        <div class="eyebrow">SYNAPSE · AI WORKPLACE COPILOT</div>
        <div style="font-family:'Space Grotesk',sans-serif;font-size:44px;font-weight:700;line-height:1.08;">
        We give the workday<br>back to the people doing the work.
        </div>
        <div class="hero-tagline">
        Synapse removes the busywork that eats a corporate workday — redundant meetings, inbox triage,
        status reporting — and hands employees back an average of
        <b style="color:{GOLD};">{latest['avg_hours_saved_per_user_week']:.1f} hours every week</b>.
        Now live across {int(latest['customers_total'])} companies and {int(latest['total_seats']):,} employees.
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<div style='margin-top:16px;'>"
                    f"<span class='pill'>SaaS · B2B</span>"
                    f"<span class='pill'>Series A</span>"
                    f"<span class='pill'>{int(latest['customers_total'])} customers</span>"
                    f"<span class='pill'>NPS {int(latest['nps'])}</span>"
                    "</div>", unsafe_allow_html=True)
    with c2:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=latest['avg_hours_saved_per_user_week'],
            number={'suffix': " hrs/wk", 'font': {'size': 38, 'color': TEXT, 'family': 'Space Grotesk'}},
            gauge={
                'axis': {'range': [0, 8], 'tickcolor': TEXT_MUTED, 'tickfont': {'color': TEXT_MUTED, 'size': 10}},
                'bar': {'color': GOLD, 'thickness': 0.28},
                'bgcolor': SURFACE_2,
                'borderwidth': 0,
                'steps': [
                    {'range': [0, 3], 'color': SURFACE_2},
                    {'range': [3, 8], 'color': "#2A2E22"},
                ],
            },
            title={'text': "Hours reclaimed / employee / week", 'font': {'size': 12.5, 'color': TEXT_MUTED}},
        ))
        fig = style_fig(fig, height=230, showlegend=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    k1, k2, k3, k4, k5 = st.columns(5)
    with k1:
        kpi_card("Annual Recurring Revenue", f"${latest['arr_usd']/1e6:.2f}M",
                  f"{pct_change(latest['arr_usd'], first['arr_usd']):.0f}% since {first['month']}", "ARR")
    with k2:
        kpi_card("Customers", f"{int(latest['customers_total'])}",
                  f"+{int(latest['customers_total'] - prev['customers_total'])} MoM", "Paying companies")
    with k3:
        kpi_card("Net Revenue / Seats", f"{int(latest['total_seats']):,}",
                  f"+{int(latest['total_seats'] - prev['total_seats']):,} MoM", "Active employee seats")
    with k4:
        kpi_card("Gross Logo Churn", f"{latest['gross_logo_churn_pct']:.1f}%",
                  f"↓ from {first['gross_logo_churn_pct']:.1f}%", "Monthly, trailing", delta_up=False)
    with k5:
        kpi_card("LTV : CAC", f"{latest['ltv_cac_ratio']:.1f}x",
                  f"vs {first['ltv_cac_ratio']:.1f}x at launch", "Healthy is generally >3x")

    st.markdown("<hr>", unsafe_allow_html=True)

    cL, cR = st.columns([1.4, 1])
    with cL:
        section_header("THE HEADLINE CHART", "ARR growth, 24 months", "Compounding monthly growth driven by new-logo acquisition and expansion within existing accounts.")
        fig = px.area(mm_f, x="month_dt", y="arr_usd", labels={"month_dt": "", "arr_usd": "ARR (USD)"})
        fig.update_traces(line_color=GOLD, fillcolor="rgba(232,163,61,0.15)")
        fig = style_fig(fig, showlegend=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with cR:
        section_header("WHY NOW", "The category is inflecting", "Hybrid work broke the old meeting-first operating rhythm — nobody has rebuilt it since.")
        st.markdown(f"""
        <div style="background:{SURFACE};border:1px solid {BORDER};border-radius:12px;padding:20px;margin-top:6px;">
        <ul style="color:{TEXT_MUTED};font-size:14px;line-height:1.9;padding-left:18px;margin:0;">
        <li><span style="color:{TEXT};">Knowledge workers spend <b style="color:{GOLD};">~21 hrs/week</b> in meetings</span> — most self-reported as low value.</li>
        <li><span style="color:{TEXT};">Inbox &amp; status-update overhead</span> consumes another 8–10 hrs/week per employee.</li>
        <li><span style="color:{TEXT};">AI copilots have crossed the trust threshold</span> for summarizing, scheduling, and triaging — not just drafting.</li>
        <li><span style="color:{TEXT};">Budget is shifting</span> from generic productivity suites to specialized time-reclamation tools with measurable ROI.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

# ========================================================================
# TRACTION & GROWTH
# ========================================================================
elif section == "Traction & Growth":
    section_header("TRACTION", "Growth across revenue, logos, and seats",
                    "24 months of compounding growth — segment mix is shifting upmarket as land-and-expand matures.")

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        kpi_card("MRR", f"${latest['mrr_usd']/1e3:.0f}K", f"+{pct_change(latest['mrr_usd'], prev['mrr_usd']):.1f}% MoM")
    with k2:
        kpi_card("ARR", f"${latest['arr_usd']/1e6:.2f}M", f"+{pct_change(latest['arr_usd'], first['arr_usd']):.0f}% in {date_range}mo")
    with k3:
        kpi_card("ARPA (monthly)", f"${latest['arpa_monthly_usd']:.0f}", f"+{pct_change(latest['arpa_monthly_usd'], first['arpa_monthly_usd']):.0f}% since launch")
    with k4:
        kpi_card("Avg Seats / Customer", f"{latest['avg_seats_per_customer']:.0f}", "Expansion within accounts", sub="Land-and-expand signal")

    st.markdown("<hr>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="section-title" style="font-size:18px;">MRR by segment</div>', unsafe_allow_html=True)
        fig = px.area(seg_f, x="month_dt", y="mrr_usd", color="segment",
                       labels={"month_dt": "", "mrr_usd": "MRR (USD)", "segment": ""})
        fig = style_fig(fig)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.markdown(f'<div class="section-title" style="font-size:18px;">Customer logos by segment</div>', unsafe_allow_html=True)
        fig = px.bar(seg_f, x="month_dt", y="logos", color="segment",
                      labels={"month_dt": "", "logos": "Customers", "segment": ""})
        fig = style_fig(fig)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    c3, c4 = st.columns(2)
    with c3:
        st.markdown(f'<div class="section-title" style="font-size:18px;">Customers &amp; seats over time</div>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=mm_f["month_dt"], y=mm_f["customers_total"], name="Customers",
                                  line=dict(color=GOLD, width=3), yaxis="y1"))
        fig.add_trace(go.Scatter(x=mm_f["month_dt"], y=mm_f["total_seats"], name="Total seats",
                                  line=dict(color=TEAL, width=3), yaxis="y2"))
        fig.update_layout(
            yaxis=dict(title="Customers", color=TEXT_MUTED, gridcolor=BORDER),
            yaxis2=dict(title="Seats", overlaying="y", side="right", color=TEXT_MUTED, showgrid=False),
        )
        fig = style_fig(fig)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c4:
        st.markdown(f'<div class="section-title" style="font-size:18px;">NPS trend</div>', unsafe_allow_html=True)
        fig = px.line(mm_f, x="month_dt", y="nps", labels={"month_dt": "", "nps": "NPS"}, markers=True)
        fig.update_traces(line_color=VIOLET)
        fig.add_hline(y=50, line_dash="dot", line_color=TEXT_MUTED, annotation_text="Industry-strong benchmark", annotation_font_color=TEXT_MUTED)
        fig = style_fig(fig, showlegend=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ========================================================================
# PRODUCT IMPACT
# ========================================================================
elif section == "Product Impact":
    section_header("PRODUCT IMPACT", "The ROI is the pitch",
                    "Every feature maps to hours given back. This is what customers renew for.")

    k1, k2, k3 = st.columns(3)
    with k1:
        kpi_card("Hours saved / employee / week", f"{latest['avg_hours_saved_per_user_week']:.1f}",
                  f"+{pct_change(latest['avg_hours_saved_per_user_week'], first['avg_hours_saved_per_user_week']):.0f}% since launch")
    with k2:
        kpi_card("Meetings reduced", f"{latest['meetings_reduced_pct']:.0f}%", "of recurring meetings cancelled/shortened")
    with k3:
        kpi_card("Emails auto-triaged (cumulative)", f"{latest['emails_auto_triaged_millions']:.1f}M", "Across all customers")

    st.markdown("<hr>", unsafe_allow_html=True)

    c1, c2 = st.columns([1.3, 1])
    with c1:
        st.markdown(f'<div class="section-title" style="font-size:18px;">Where the time comes from</div>', unsafe_allow_html=True)
        feat_sorted = feat.sort_values("avg_minutes_saved_per_user_per_week")
        fig = px.bar(feat_sorted, x="avg_minutes_saved_per_user_per_week", y="feature", orientation="h",
                      labels={"avg_minutes_saved_per_user_per_week": "Minutes saved / user / week", "feature": ""},
                      color="avg_minutes_saved_per_user_per_week", color_continuous_scale=[SURFACE_2, GOLD])
        fig.update_coloraxes(showscale=False)
        fig = style_fig(fig, height=340, showlegend=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.markdown(f'<div class="section-title" style="font-size:18px;">Feature adoption rate</div>', unsafe_allow_html=True)
        feat_sorted2 = feat.sort_values("adoption_rate_pct")
        fig = px.bar(feat_sorted2, x="adoption_rate_pct", y="feature", orientation="h",
                      labels={"adoption_rate_pct": "% of accounts using weekly", "feature": ""})
        fig.update_traces(marker_color=TEAL)
        fig = style_fig(fig, height=340, showlegend=False)
        fig.update_yaxes(showticklabels=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown("<hr>", unsafe_allow_html=True)
    section_header("MEETING LOAD", "Meetings reduced vs. hours saved, over time",
                    "As meeting-reduction tooling matures, the two metrics move together — direct causal story for the ROI slide.")
    fig = go.Figure()
    fig.add_trace(go.Bar(x=mm_f["month_dt"], y=mm_f["meetings_reduced_pct"], name="Meetings reduced (%)",
                          marker_color=SURFACE_2, marker_line_color=BORDER, marker_line_width=1))
    fig.add_trace(go.Scatter(x=mm_f["month_dt"], y=mm_f["avg_hours_saved_per_user_week"] * 10, name="Hours saved (x10, scaled)",
                              line=dict(color=GOLD, width=3), yaxis="y1"))
    fig = style_fig(fig)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ========================================================================
# UNIT ECONOMICS
# ========================================================================
elif section == "Unit Economics":
    section_header("UNIT ECONOMICS", "The model works at scale",
                    "CAC is falling as inbound and expansion revenue grow; LTV:CAC has cleared 3x and is still climbing.")

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        kpi_card("CAC", f"${latest['cac_usd']:,.0f}", f"↓{pct_change(first['cac_usd'], latest['cac_usd']):.0f}% since launch", delta_up=False)
    with k2:
        kpi_card("LTV", f"${latest['ltv_usd']:,.0f}", f"+{pct_change(latest['ltv_usd'], first['ltv_usd']):.0f}% since launch")
    with k3:
        kpi_card("LTV : CAC", f"{latest['ltv_cac_ratio']:.1f}x", "Target for Series A: 3x+")
    with k4:
        kpi_card("Gross Logo Churn (monthly)", f"{latest['gross_logo_churn_pct']:.1f}%", "Trending down", delta_up=False)

    st.markdown("<hr>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="section-title" style="font-size:18px;">CAC vs LTV over time</div>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=mm_f["month_dt"], y=mm_f["cac_usd"], name="CAC", line=dict(color=CORAL, width=3)))
        fig.add_trace(go.Scatter(x=mm_f["month_dt"], y=mm_f["ltv_usd"], name="LTV", line=dict(color=TEAL, width=3)))
        fig = style_fig(fig)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.markdown(f'<div class="section-title" style="font-size:18px;">LTV:CAC ratio trend</div>', unsafe_allow_html=True)
        fig = px.area(mm_f, x="month_dt", y="ltv_cac_ratio", labels={"month_dt": "", "ltv_cac_ratio": "LTV:CAC"})
        fig.update_traces(line_color=GOLD, fillcolor="rgba(232,163,61,0.12)")
        fig.add_hline(y=3, line_dash="dot", line_color=TEXT_MUTED, annotation_text="Healthy SaaS benchmark (3x)", annotation_font_color=TEXT_MUTED)
        fig = style_fig(fig, showlegend=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(f'<div class="section-title" style="font-size:18px;">Churn trend</div>', unsafe_allow_html=True)
    fig = px.bar(mm_f, x="month_dt", y="gross_logo_churn_pct", labels={"month_dt": "", "gross_logo_churn_pct": "Gross logo churn %"})
    fig.update_traces(marker_color=CORAL, opacity=0.85)
    fig = style_fig(fig, height=300, showlegend=False)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ========================================================================
# CUSTOMERS & PROOF
# ========================================================================
elif section == "Customers & Proof":
    section_header("SOCIAL PROOF", "What customers say — and what the data shows",
                    "A sample of the 120 accounts on the platform today, plus direct quotes from champions across segments.")

    tcols = st.columns(4)
    for i, row in test.iterrows():
        with tcols[i % 4]:
            st.markdown(f"""
            <div class="quote-card">
                <div class="quote-text">"{row['quote']}"</div>
                <div class="quote-attr">{row['company']}</div>
                <div class="quote-role">{row['role']} · {row['segment']}</div>
                <div style="margin-top:10px;color:{GOLD};font-size:13px;font-weight:600;">
                    {row['hours_saved_week']} hrs/wk saved · NPS {row['nps_score']}
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)
    section_header("ACCOUNT HEALTH", "Customer roster (sample)", "Filter by segment or industry to explore account-level health, engagement, and renewal signal.")

    fc1, fc2, fc3 = st.columns(3)
    with fc1:
        seg_filter = st.multiselect("Segment", options=sorted(cust["segment"].unique()), default=list(cust["segment"].unique()))
    with fc2:
        ind_filter = st.multiselect("Industry", options=sorted(cust["industry"].unique()), default=list(cust["industry"].unique()))
    with fc3:
        min_health = st.slider("Minimum health score", 0, 100, 0)

    filtered = cust[
        cust["segment"].isin(seg_filter) &
        cust["industry"].isin(ind_filter) &
        (cust["health_score"] >= min_health)
    ]

    st.markdown(f"<div style='color:{TEXT_MUTED};font-size:13px;margin-bottom:8px;'>Showing {len(filtered)} of {len(cust)} accounts</div>", unsafe_allow_html=True)
    st.dataframe(
        filtered[["company_name", "industry", "segment", "plan", "seats", "mrr_usd",
                  "health_score", "dau_mau_engagement", "avg_hours_saved_per_user_week", "renewal_likelihood"]]
        .rename(columns={
            "company_name": "Company", "industry": "Industry", "segment": "Segment", "plan": "Plan",
            "seats": "Seats", "mrr_usd": "MRR ($)", "health_score": "Health Score",
            "dau_mau_engagement": "DAU/MAU", "avg_hours_saved_per_user_week": "Hrs Saved/Wk",
            "renewal_likelihood": "Renewal Likelihood"
        })
        .sort_values("MRR ($)", ascending=False),
        use_container_width=True, height=420,
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="section-title" style="font-size:18px;">MRR by industry</div>', unsafe_allow_html=True)
        ind_mrr = cust.groupby("industry", as_index=False)["mrr_usd"].sum().sort_values("mrr_usd")
        fig = px.bar(ind_mrr, x="mrr_usd", y="industry", orientation="h", labels={"mrr_usd": "MRR (USD)", "industry": ""})
        fig.update_traces(marker_color=TEAL)
        fig = style_fig(fig, height=340, showlegend=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.markdown(f'<div class="section-title" style="font-size:18px;">Engagement vs. health score</div>', unsafe_allow_html=True)
        fig = px.scatter(cust, x="health_score", y="dau_mau_engagement", color="segment", size="mrr_usd",
                          labels={"health_score": "Health score", "dau_mau_engagement": "DAU/MAU engagement", "segment": ""},
                          hover_data=["company_name"])
        fig = style_fig(fig, height=340)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# ========================================================================
# MARKET & THE ASK
# ========================================================================
elif section == "Market & The Ask":
    section_header("MARKET SIZE", "A large, underserved wedge into a massive category",
                    "Workplace productivity software is a mature category; AI-native time-reclamation is a new, fast-growing wedge within it.")

    c1, c2 = st.columns([1, 1.2])
    with c1:
        tam_data = pd.DataFrame({
            "Market": ["TAM — Global workplace productivity software",
                       "SAM — Mid-market & enterprise AI copilots",
                       "SOM — Reachable in 3 years, current GTM motion"],
            "Value ($B)": [58, 14, 1.2],
        })
        fig = go.Figure(go.Funnel(
            y=tam_data["Market"],
            x=tam_data["Value ($B)"],
            textinfo="value+percent initial",
            marker=dict(color=[SURFACE_2, TEAL, GOLD]),
            connector=dict(line=dict(color=BORDER, width=1)),
        ))
        fig = style_fig(fig, height=340, showlegend=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.markdown(f"""
        <div style="background:{SURFACE};border:1px solid {BORDER};border-radius:12px;padding:22px;">
        <div style="font-family:'Space Grotesk',sans-serif;font-size:17px;font-weight:700;margin-bottom:10px;">Why this wedge, why now</div>
        <ul style="color:{TEXT_MUTED};font-size:14px;line-height:2;padding-left:18px;margin:0;">
        <li><span style="color:{TEXT};">$58B</span> global workplace productivity software market growing ~9% annually.</li>
        <li><span style="color:{TEXT};">$14B</span> serviceable slice: mid-market and enterprise buyers actively budgeting for AI-native tools in 2026.</li>
        <li><span style="color:{TEXT};">$1.2B</span> obtainable in 3 years at current sales capacity and expansion rate — a beachhead, not the ceiling.</li>
        <li>Land motion starts with a single team (avg. {int(latest['avg_seats_per_customer'])} seats) and expands company-wide — same pattern seen in Slack, Notion, and Figma's early growth.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    section_header("THE ASK", "Series A — $12M to scale go-to-market",
                    "We've proven the product reduces meeting load and saves measurable hours at 400+ companies. This round accelerates enterprise sales and deepens the AI reasoning layer.")

    ask = pd.DataFrame({
        "Use of funds": ["Enterprise sales & CS", "AI/ML R&D", "International expansion", "G&A / operations"],
        "Allocation (%)": [42, 30, 18, 10],
    })
    c1, c2 = st.columns([1, 1.3])
    with c1:
        fig = px.pie(ask, names="Use of funds", values="Allocation (%)", hole=0.55)
        fig.update_traces(textinfo="percent+label", textfont_color=TEXT)
        fig = style_fig(fig, height=340, showlegend=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.markdown(f"""
        <div style="background:{SURFACE};border:1px solid {BORDER};border-radius:12px;padding:22px;height:100%;">
        <div style="font-family:'Space Grotesk',sans-serif;font-size:17px;font-weight:700;margin-bottom:14px;">18-month milestones</div>
        <div style="color:{TEXT_MUTED};font-size:14px;line-height:2.1;">
        <div><span style="color:{GOLD};font-weight:600;">$8M ARR →</span> exit velocity target within 18 months (from ${latest['arr_usd']/1e6:.1f}M today)</div>
        <div><span style="color:{TEAL};font-weight:600;">120+ enterprise logos</span> via expanded direct sales team</div>
        <div><span style="color:{VIOLET};font-weight:600;">Native integrations</span> with the top 10 enterprise calendar, chat & CRM tools</div>
        <div><span style="color:{TEXT};font-weight:600;">Maintain LTV:CAC above 4x</span> while scaling CAC-efficient channels</div>
        </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)
    st.markdown(f"""
    <div style="text-align:center;color:{TEXT_MUTED};font-size:13px;padding:14px;">
    Synapse · Investor Overview · Data as of {latest['month']} · Confidential — for discussion purposes only
    </div>
    """, unsafe_allow_html=True)
