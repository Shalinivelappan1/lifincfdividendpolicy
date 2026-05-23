import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from scipy.optimize import brentq
import random

st.set_page_config(
    page_title="Payout Policy Lab",
    page_icon="💸",
    layout="wide"
)

def pct(x, d=4): return f"{round(x, d)}%"
def currency(x): return f"₹{x:,.2f}"

st.title("💸 Experiential Learning Lab: Payout Policy")

st.markdown("""
Welcome to the **Payout Policy Learning Platform**.

This app covers:
- Introduction to Payout Policy
- Dividends — Types & Forms
- Dividend Theories (Relevance vs Irrelevance)
- MM Dividend Irrelevance Theorem
- Walter's Model
- Gordon's Model
- Stable Dividend Policy
- Constant Payout Ratio Policy
- Residual Dividend Policy
- Share Buybacks (Repurchase)
- Buyback vs Dividend
- Dividend Policy in India
- Bonus Shares & Stock Splits
- Lintner's Model
- Clientele Effect
- Signalling Theory of Dividends
- Tax Considerations
- Corporate Governance & Payout

through:
✅ Interactive calculators  
✅ Step-by-step solvers  
✅ Visual diagrams  
✅ Indian corporate examples  
✅ Quiz engine  
✅ Formula cheat sheet  
✅ Case-based learning
""")

menu = st.sidebar.radio("Choose Module", [
    "Introduction",
    "Types of Dividends",
    "MM Dividend Irrelevance",
    "Walter's Model",
    "Gordon's Growth Model",
    "Residual Dividend Policy",
    "Stable vs Constant Payout",
    "Lintner's Model",
    "Clientele Effect",
    "Signalling Theory",
    "Share Buyback (Repurchase)",
    "Buyback vs Dividend",
    "Bonus Shares & Stock Split",
    "Tax & Dividend Policy",
    "Payout Policy in India",
    "Corporate Governance & Payout",
    "Step-by-Step Solver",
    "AI Hint System",
    "Quiz Engine",
    "Excel Formula Trainer",
    "Formula Cheat Sheet",
    "Common Student Mistakes",
    "Advanced Quiz Bank",
    "Progress Tracker",
    "Case-Based Learning",
])

# =========================================================
if menu == "Introduction":
    st.header("📘 Introduction to Payout Policy")
    st.markdown("""
## What is Payout Policy?

**Payout policy** refers to management's decisions about how much of the firm's
earnings to distribute to shareholders vs retain for reinvestment.

### Two Core Decisions:
1. **How much to pay out?** → Dividend payout ratio
2. **How to pay out?** → Cash dividend, buyback, bonus shares, or combination

---

## Key Forms of Payout
""")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("""
**Cash Dividend**
- Regular/interim/special
- Reduces cash + retained earnings
- Taxed as ordinary income in India
- Most common form
        """)
    with col2:
        st.warning("""
**Share Buyback**
- Company repurchases own shares
- Reduces shares outstanding → EPS rises
- Tax-efficient vs dividend
- Signals undervaluation
        """)
    with col3:
        st.success("""
**Bonus Shares**
- Free shares to existing holders
- No cash outflow
- Capitalises reserves
- Improves liquidity
        """)

    st.markdown("""
---
## Central Question: Does Payout Policy Matter?

| Position | School | Key Argument |
|---|---|---|
| **Irrelevant** | MM (1961) | In perfect markets, dividend policy doesn't affect firm value |
| **Relevant — Dividends matter** | Gordon, Walter | Investors prefer certain dividends (bird-in-hand) |
| **Relevant — Buybacks matter** | Tax preference | Buybacks more tax-efficient than dividends |

---
## Indian Context

| Feature | Detail |
|---|---|
| DDT abolished | From AY 2021-22; dividends taxed in hands of shareholders |
| Dividend tax rate | Slab rate (up to 30% + surcharge for HNIs) |
| Buyback tax | 20% tax on company (Section 115QA) |
| SEBI rules | Listed firms must declare dividend policy |
| Typical payout ratios | IT sector: 40-80% | FMCG: 60-90% | Infra: 5-20% |
""")

# =========================================================
elif menu == "Types of Dividends":
    st.header("💰 Types of Dividends")

    st.markdown("""
## Classification of Dividends
""")
    types_df = pd.DataFrame({
        "Type": [
            "Regular (Final) Dividend",
            "Interim Dividend",
            "Special / Extra Dividend",
            "Stock Dividend (Bonus)",
            "Property Dividend",
            "Scrip Dividend",
            "Liquidating Dividend",
        ],
        "Description": [
            "Declared at year-end after annual results",
            "Declared during the year before final accounts",
            "One-time large dividend from extraordinary profits",
            "Additional shares instead of cash",
            "Distribution of company's assets (rare)",
            "Promissory note to pay later; deferred cash",
            "Return of capital when firm winds down",
        ],
        "Cash Flow": ["Yes","Yes","Yes","No","No/Asset","Deferred","Yes (capital)"],
        "Indian Example": [
            "TCS FY24: ₹28 final + special",
            "Infosys interim dividends quarterly",
            "TCS special ₹18/share (2022)",
            "HDFC Bank 1:1 bonus (2019)",
            "Rare in Indian context",
            "Some PSUs use scrip dividends",
            "Shutdown/merger scenarios"
        ]
    })
    st.table(types_df)

    st.subheader("📅 Dividend Timeline — Key Dates")
    timeline = pd.DataFrame({
        "Date": ["Declaration Date", "Ex-Dividend Date", "Record Date", "Payment Date"],
        "What Happens": [
            "Board declares dividend; creates legal liability",
            "Share trades WITHOUT right to dividend (T+1 before record)",
            "Shareholders on register on this date receive dividend",
            "Dividend actually paid to eligible shareholders"
        ],
        "Price Impact": [
            "Share price may rise",
            "Share price falls by approx. dividend amount",
            "No price impact",
            "No price impact"
        ]
    })
    st.table(timeline)

    st.subheader("🔢 Dividend Metrics Calculator")
    col1, col2, col3 = st.columns(3)
    with col1:
        dps = st.number_input("Dividend Per Share (₹)", value=20.0)
        eps = st.number_input("Earnings Per Share (₹)", value=50.0)
    with col2:
        cmp = st.number_input("Current Market Price (₹)", value=500.0)
        face_val = st.number_input("Face Value (₹)", value=10.0)
    with col3:
        st.markdown("**Metrics:**")

    payout_ratio = dps / eps * 100 if eps > 0 else 0
    div_yield = dps / cmp * 100 if cmp > 0 else 0
    div_on_fv = dps / face_val * 100 if face_val > 0 else 0
    retention = 100 - payout_ratio

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Payout Ratio", pct(payout_ratio))
    col2.metric("Dividend Yield", pct(div_yield))
    col3.metric("Dividend on Face Value", pct(div_on_fv))
    col4.metric("Retention Ratio (b)", pct(retention))

    st.info(f"""
**Note:** Indian companies often declare dividends as % of face value.
₹{dps} DPS on face value of ₹{face_val} = **{round(div_on_fv,1)}% dividend**.
This is different from dividend yield (which is % of market price).
""")

# =========================================================
elif menu == "MM Dividend Irrelevance":
    st.header("🎓 MM Dividend Irrelevance Theorem (1961)")
    st.markdown("""
## Modigliani-Miller (MM) Proposition

> **In perfect capital markets, dividend policy is irrelevant to firm value.**

### Perfect Market Assumptions
- No taxes (no difference between dividend and capital gain)
- No transaction costs
- No information asymmetry
- Rational investors
- Firm's investment policy is fixed

### The Logic

$$V_0 = \\frac{D_1 + P_1}{1 + K_e}$$

Firm value depends on **earnings from investments**, NOT how those earnings are distributed.

If a firm pays more dividend → must issue new equity to fund investments →
new shareholders dilute existing shareholders → price drop = dividend paid.
**Net effect = zero.**

## Formula

$$P_0 = \\frac{D_1 + P_1}{1 + K_e}$$

$$P_1 = P_0(1 + K_e) - D_1$$
""")

    col1, col2, col3 = st.columns(3)
    with col1:
        p0_mm = st.number_input("Current Price P₀ (₹)", value=100.0)
        ke_mm = st.number_input("Required Return Ke (%)", value=10.0)
    with col2:
        d1_mm = st.number_input("Dividend D₁ (₹)", value=5.0)
    with col3:
        st.markdown("**Results:**")

    p1_mm = p0_mm * (1 + ke_mm/100) - d1_mm
    total_return = d1_mm + (p1_mm - p0_mm)
    actual_ke = total_return / p0_mm * 100

    col1, col2, col3 = st.columns(3)
    col1.metric("P₁ (after dividend)", currency(p1_mm))
    col2.metric("Total Return", currency(total_return))
    col3.metric("Actual Ke", pct(actual_ke))

    st.success(f"P₁ = P₀(1+Ke) - D₁ = {p0_mm}×{1+ke_mm/100} - {d1_mm} = ₹{round(p1_mm,4)}")
    st.info("Total return = Dividend + Capital Gain = Ke × P₀ regardless of dividend amount")

    st.subheader("📊 MM Irrelevance — Different Dividend Scenarios")
    d1_vals = [0, 2, 5, 8, 10]
    p1_vals = [p0_mm*(1+ke_mm/100)-d for d in d1_vals]
    total_returns = [d + (p1-p0_mm) for d, p1 in zip(d1_vals, p1_vals)]

    df_mm = pd.DataFrame({
        "Dividend D₁ (₹)": d1_vals,
        "P₁ (₹)": [round(p,2) for p in p1_vals],
        "Capital Gain (₹)": [round(p-p0_mm,2) for p in p1_vals],
        "Total Return (₹)": [round(r,2) for r in total_returns],
    })
    st.table(df_mm)
    st.success("✅ Total return is always the SAME regardless of dividend — MM Irrelevance confirmed!")

    st.subheader("⚠️ Why MM Fails in Practice")
    failures = [
        "**Taxes:** Dividends taxed at higher rates than capital gains → buybacks preferred",
        "**Transaction costs:** Investors cannot cheaply replicate/undo dividends",
        "**Signalling:** Dividends signal management's confidence in future earnings",
        "**Agency costs:** Dividends reduce free cash flow available for misuse",
        "**Clientele effect:** Different investors prefer different payout levels",
    ]
    for f in failures:
        st.markdown(f"- {f}")

# =========================================================
elif menu == "Walter's Model":
    st.header("📈 Walter's Model of Dividend Relevance")
    st.markdown("""
## Walter's Model (1956)

Walter argued that dividend policy IS relevant because the relationship between
the firm's **Internal Rate of Return (r)** and the **Cost of Equity (Ke)** determines
whether paying or retaining earnings is more valuable.

## Formula

$$P = \\frac{D + (r/K_e)(E - D)}{K_e}$$

Where:
- **D** = Dividend per share
- **E** = Earnings per share
- **r** = Internal rate of return (profitability of reinvestment)
- **Ke** = Cost of equity (required return)

## Decision Rule

| Condition | Optimal Policy | Reason |
|---|---|---|
| **r > Ke** (Growth firm) | Retain all earnings (D = 0) | Firm earns more than shareholders can |
| **r = Ke** (Normal firm) | Dividend policy irrelevant | Same return inside or outside |
| **r < Ke** (Declining firm) | Pay out all earnings (D = E) | Shareholders earn more elsewhere |
""")

    col1, col2 = st.columns(2)
    with col1:
        eps_w = st.number_input("EPS (₹)", value=10.0, key="w_eps")
        dps_w = st.number_input("DPS (₹)", value=5.0, key="w_dps")
        r_w = st.number_input("Internal Rate of Return r (%)", value=15.0)
        ke_w = st.number_input("Cost of Equity Ke (%)", value=12.0)

    p_walter = (dps_w + (r_w/ke_w)*(eps_w - dps_w)) / (ke_w/100)

    col1, col2, col3 = st.columns(3)
    col1.metric("Market Price (Walter)", currency(p_walter))

    if r_w > ke_w:
        st.success(f"r ({r_w}%) > Ke ({ke_w}%) → **GROWTH FIRM** → Retain all (D=0 maximises P)")
        p_max = (0 + (r_w/ke_w)*(eps_w - 0)) / (ke_w/100)
        st.metric("Price if D=0 (optimal)", currency(p_max))
    elif r_w < ke_w:
        st.error(f"r ({r_w}%) < Ke ({ke_w}%) → **DECLINING FIRM** → Pay out all (D=E maximises P)")
        p_max = (eps_w + (r_w/ke_w)*(eps_w - eps_w)) / (ke_w/100)
        st.metric("Price if D=EPS (optimal)", currency(p_max))
    else:
        st.info(f"r ({r_w}%) = Ke ({ke_w}%) → **NORMAL FIRM** → Dividend policy irrelevant")

    # Sensitivity chart
    dps_range = np.arange(0, eps_w+0.5, 0.5)
    prices_w = [(d + (r_w/ke_w)*(eps_w-d)) / (ke_w/100) for d in dps_range]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dps_range, y=prices_w, mode='lines',
                             name='Market Price', line=dict(color='#174EA6', width=2)))
    fig.add_vline(x=dps_w, line_dash="dash", line_color="red",
                  annotation_text=f"Current DPS=₹{dps_w}")
    fig.update_layout(title="Walter's Model: Price vs Dividend",
                      xaxis_title="Dividend Per Share (₹)", yaxis_title="Market Price (₹)")
    st.plotly_chart(fig, use_container_width=True)

    st.warning("""
**Limitations of Walter's Model:**
- Assumes r is constant (unrealistic)
- Assumes 100% equity financing
- Ignores external financing option
- Ignores risk and time value fully
""")

# =========================================================
elif menu == "Gordon's Growth Model":
    st.header("🌱 Gordon's Growth Model")
    st.markdown("""
## Gordon's Model (1962)

Gordon argued that **investors prefer dividends over capital gains** (bird-in-hand argument)
because dividends are certain whereas capital gains are uncertain.

## Formula

$$P_0 = \\frac{E(1-b)}{K_e - br}$$

Where:
- **E** = EPS
- **b** = Retention ratio (ploughback ratio) = 1 − payout ratio
- **(1-b)** = Dividend payout ratio
- **r** = Internal rate of return
- **Ke** = Cost of equity
- **g = br** = Dividend growth rate

## Same as DDM (Gordon Growth Model for pricing):

$$P_0 = \\frac{D_1}{K_e - g} = \\frac{D_0(1+g)}{K_e - g}$$
""")

    col1, col2 = st.columns(2)
    with col1:
        eps_g = st.number_input("EPS (₹)", value=10.0, key="g_eps")
        b_g = st.slider("Retention Ratio b (0 = full payout)", 0.0, 1.0, 0.5)
        r_g = st.number_input("Internal Rate of Return r (%)", value=15.0, key="g_r")
        ke_g = st.number_input("Cost of Equity Ke (%)", value=12.0, key="g_ke")
    with col2:
        g_g = b_g * r_g  # growth rate
        dps_g = eps_g * (1 - b_g)
        st.metric("Dividend Payout (1-b)", pct((1-b_g)*100))
        st.metric("Dividend per Share", currency(dps_g))
        st.metric("Growth Rate g = br", pct(g_g))

    if ke_g/100 > g_g/100:
        p_gordon = eps_g*(1-b_g) / (ke_g/100 - g_g/100)
        st.success(f"**P₀ = E(1-b)/(Ke-g) = {eps_g}×{1-b_g}/{ke_g/100-g_g/100:.4f} = ₹{round(p_gordon,4)}**")
        col1.metric("Stock Price (Gordon)", currency(p_gordon))
    else:
        st.error("Ke must be > g for Gordon's model. Adjust inputs.")

    # Gordon's prediction by firm type
    b_range = np.arange(0, 1.01, 0.05)
    prices_gordon = []
    for b in b_range:
        g = b * r_g
        if ke_g/100 > g/100:
            p = eps_g*(1-b) / (ke_g/100 - g/100)
        else:
            p = np.nan
        prices_gordon.append(p)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=b_range, y=prices_gordon, mode='lines',
                             name='Stock Price', line=dict(color='#174EA6', width=2)))
    fig.add_vline(x=b_g, line_dash="dash", line_color="red",
                  annotation_text=f"Current b={b_g}")
    fig.update_layout(title="Gordon's Model: Price vs Retention Ratio",
                      xaxis_title="Retention Ratio (b)", yaxis_title="Stock Price (₹)")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Gordon vs Walter: Same Decision Rules")
    st.info("""
Both Walter and Gordon reach the same conclusion:
- **r > Ke:** Retain more (higher b → higher price)
- **r = Ke:** Payout policy irrelevant
- **r < Ke:** Pay out more (lower b → higher price)

**Bird-in-hand argument (Gordon):** Investors discount future dividends at a higher
rate than near-term dividends. Therefore, paying dividends NOW reduces uncertainty
and increases value. (Counter-argument by MM: risk depends on firm's assets, not timing of payout.)
""")

# =========================================================
elif menu == "Residual Dividend Policy":
    st.header("🏗️ Residual Dividend Policy")
    st.markdown("""
## What is Residual Dividend Policy?

A firm pays dividends only from **residual earnings** after funding all
positive NPV investment opportunities.

$$\\text{Residual Dividend} = \\text{Net Income} - (\\text{Equity fraction} \\times \\text{Total Capital Budget})$$

### Steps:
1. Determine optimal capital budget (all +NPV projects)
2. Fund the equity portion from retained earnings
3. Pay the **remainder** as dividend

### Decision Rule

$$\\text{Dividend} = \\max(0, \\text{Net Income} - \\text{Target Equity} \\times \\text{Capital Budget})$$
""")

    col1, col2, col3 = st.columns(3)
    with col1:
        net_income = st.number_input("Net Income (₹ Cr)", value=500.0)
        cap_budget = st.number_input("Optimal Capital Budget (₹ Cr)", value=400.0)
    with col2:
        target_equity_ratio = st.slider("Target Equity Ratio (D/V = 1 - this)", 0.3, 0.9, 0.6)
    with col3:
        st.markdown("**Results:**")

    equity_needed = target_equity_ratio * cap_budget
    residual_dividend = max(0, net_income - equity_needed)
    dividend_payout = residual_dividend / net_income * 100 if net_income > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Equity Needed for Capex", f"₹{round(equity_needed,2)} Cr")
    col2.metric("Residual for Dividend", f"₹{round(residual_dividend,2)} Cr")
    col3.metric("Payout Ratio", pct(dividend_payout))
    col4.metric("Retained Earnings", f"₹{round(net_income-residual_dividend,2)} Cr")

    if residual_dividend > 0:
        st.success(f"**Pay ₹{round(residual_dividend,2)} Cr as dividend** (residual after funding capex)")
    else:
        st.warning("No residual — all earnings needed for capital projects. Zero dividend.")

    # Sensitivity
    budget_range = np.arange(0, net_income/target_equity_ratio+50, 20)
    dividends_r = [max(0, net_income - target_equity_ratio*b) for b in budget_range]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=budget_range, y=dividends_r, mode='lines',
                             name='Residual Dividend', line=dict(color='#174EA6', width=2)))
    fig.add_vline(x=cap_budget, line_dash="dash", line_color="red",
                  annotation_text=f"Current Budget=₹{cap_budget}Cr")
    fig.update_layout(title="Residual Dividend vs Capital Budget",
                      xaxis_title="Capital Budget (₹ Cr)", yaxis_title="Dividend (₹ Cr)")
    st.plotly_chart(fig, use_container_width=True)

    st.info("""
**Drawback of Pure Residual Policy:**
Dividends are highly volatile (dependent on investment opportunities).
This is why firms use a **smoothed residual policy** — set a target payout
and only gradually adjust it.
""")

# =========================================================
elif menu == "Stable vs Constant Payout":
    st.header("📊 Stable Dividend Policy vs Constant Payout Ratio")
    st.markdown("""
## Three Common Policies
""")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("""
**Stable Dividend Policy**
- Fixed ₹ per share dividend
- Dividend grows slowly over time
- Very low volatility for investors
- Most popular among Indian bluechips
- e.g. HUL: ₹17-19/share consistently
        """)
    with col2:
        st.warning("""
**Constant Payout Ratio**
- Fixed % of EPS paid as dividend
- Dividend fluctuates with earnings
- Transparent but volatile
- Less preferred by income investors
- e.g. Pay 40% of EPS every year
        """)
    with col3:
        st.success("""
**Residual + Stable**
- Target long-run payout ratio
- Adjust slowly toward target
- Best of both worlds
- Lintner's model
- Most firms in practice
        """)

    st.subheader("🔢 Side-by-Side Comparison Calculator")

    n_yrs = 5
    earnings = [40, 55, 35, 60, 70]  # simulated EPS
    stable_dps = st.number_input("Stable Dividend (₹ per share)", value=18.0)
    payout_pct = st.number_input("Constant Payout Ratio (%)", value=40.0)

    df_comp = pd.DataFrame({
        "Year": list(range(1, n_yrs+1)),
        "EPS (₹)": earnings,
        "Stable Dividend (₹)": [stable_dps]*n_yrs,
        "Constant Payout Div (₹)": [round(e*payout_pct/100,2) for e in earnings],
    })
    st.dataframe(df_comp, use_container_width=True)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_comp["Year"], y=df_comp["EPS (₹)"],
                             name="EPS", line=dict(color='gray', dash='dot')))
    fig.add_trace(go.Scatter(x=df_comp["Year"], y=df_comp["Stable Dividend (₹)"],
                             name="Stable Dividend", line=dict(color='blue', width=2)))
    fig.add_trace(go.Scatter(x=df_comp["Year"], y=df_comp["Constant Payout Div (₹)"],
                             name="Constant Payout", line=dict(color='red', width=2)))
    fig.update_layout(title="Stable vs Constant Payout Dividend",
                      xaxis_title="Year", yaxis_title="₹ per Share")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Lintner's Model":
    st.header("📐 Lintner's Model of Dividend Smoothing")
    st.markdown("""
## Lintner's Model (1956)

Based on surveys of corporate managers, Lintner found that firms:
1. Have a **long-run target payout ratio**
2. Adjust dividends **slowly and partially** toward the target each year
3. **Never cut dividends** unless forced (sticky dividends)

## Formula

$$\\Delta D_t = \\text{SOA} \\times (D^* - D_{t-1})$$

$$D^* = \\text{Target Payout Ratio} \\times EPS_t$$

$$D_t = D_{t-1} + \\Delta D_t$$

Where **SOA** = Speed of Adjustment (0 to 1)
- SOA = 1: Full immediate adjustment to target
- SOA = 0: No adjustment (dividend stays fixed)
- Typical SOA: 0.3 – 0.5 for Indian firms
""")

    col1, col2 = st.columns(2)
    with col1:
        target_pr = st.number_input("Target Payout Ratio (%)", value=40.0)
        soa = st.slider("Speed of Adjustment (SOA)", 0.1, 1.0, 0.4)
        initial_dps = st.number_input("Initial Dividend D₀ (₹)", value=8.0)
    with col2:
        n_lint = 6
        eps_lint = []
        for i in range(n_lint):
            ep = st.number_input(f"EPS Year {i+1} (₹)", value=[20.0,25.0,18.0,28.0,30.0,35.0][i],
                                 key=f"lint_eps_{i}")
            eps_lint.append(ep)

    dps_lintner = [initial_dps]
    for i in range(n_lint):
        target_dps = target_pr/100 * eps_lint[i]
        delta = soa * (target_dps - dps_lintner[-1])
        new_dps = dps_lintner[-1] + delta
        dps_lintner.append(new_dps)

    target_dps_list = [target_pr/100*e for e in eps_lint]
    actual_dps_list = dps_lintner[1:]

    df_lint = pd.DataFrame({
        "Year": list(range(1, n_lint+1)),
        "EPS (₹)": eps_lint,
        "Target DPS (₹)": [round(t,2) for t in target_dps_list],
        "Actual DPS — Lintner (₹)": [round(d,2) for d in actual_dps_list],
        "Payout Ratio (%)": [round(d/e*100,2) if e > 0 else 0 for d,e in zip(actual_dps_list, eps_lint)],
    })
    st.dataframe(df_lint, use_container_width=True)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_lint["Year"], y=df_lint["Target DPS (₹)"],
                             name="Target DPS", line=dict(dash='dash', color='red')))
    fig.add_trace(go.Scatter(x=df_lint["Year"], y=df_lint["Actual DPS — Lintner (₹)"],
                             name="Actual DPS (Lintner)", line=dict(color='blue', width=2)))
    fig.add_trace(go.Scatter(x=df_lint["Year"], y=df_lint["EPS (₹)"],
                             name="EPS", line=dict(dash='dot', color='gray')))
    fig.update_layout(title=f"Lintner's Model (SOA={soa}, Target Payout={target_pr}%)",
                      xaxis_title="Year", yaxis_title="₹ per Share")
    st.plotly_chart(fig, use_container_width=True)

    st.info(f"With SOA = {soa}: Firm closes {soa*100:.0f}% of the gap between target and actual dividend each year.")

# =========================================================
elif menu == "Clientele Effect":
    st.header("👥 Clientele Effect")
    st.markdown("""
## What is the Clientele Effect?

Different investors (clienteles) have **different preferences** for dividends vs capital gains,
based on their tax situation and income needs.

**MM's response:** Even if clientele effects exist, the firm's value is unaffected because
investors can simply choose firms that match their preference. Supply adjusts to demand.

## Investor Clientele Groups

| Clientele | Preference | Why |
|---|---|---|
| **Retired individuals / pensioners** | High dividends | Regular income; low capital gains tax (exemption) |
| **High-income individuals** | Low dividends | Dividends taxed at slab rate (up to 42%); prefer capital gains |
| **Tax-exempt institutions (NGOs, PFs)** | High dividends | No tax; regular cash preferred |
| **Growth-oriented investors** | Low dividends | Prefer capital appreciation |
| **Foreign Institutional Investors (FIIs)** | Moderate | Depends on India-home country tax treaty |
""")

    st.subheader("🔢 After-tax Return Calculator by Investor Type")

    col1, col2, col3 = st.columns(3)
    with col1:
        dps_c = st.number_input("DPS (₹)", value=20.0, key="c_dps")
        p0_c = st.number_input("Share Price P₀ (₹)", value=500.0, key="c_p0")
    with col2:
        p1_c = st.number_input("Share Price P₁ (₹)", value=540.0, key="c_p1")
    with col3:
        div_tax = st.number_input("Dividend Tax Rate (%)", value=30.0)
        cg_tax = st.number_input("Capital Gain Tax Rate (%)", value=10.0)

    div_yield = dps_c / p0_c * 100
    cap_gain_yield = (p1_c - p0_c) / p0_c * 100
    total_pretax = div_yield + cap_gain_yield

    after_tax_div = dps_c * (1 - div_tax/100)
    after_tax_cg = (p1_c - p0_c) * (1 - cg_tax/100)
    after_tax_total = (after_tax_div + after_tax_cg) / p0_c * 100

    col1, col2, col3 = st.columns(3)
    col1.metric("Pre-tax Total Return", pct(total_pretax))
    col2.metric("After-tax Dividend Return", pct(after_tax_div/p0_c*100))
    col3.metric("After-tax Total Return", pct(after_tax_total))

    st.info(f"""
With dividend tax = {div_tax}% and LTCG tax = {cg_tax}%:
- A high-tax investor loses more from dividends → prefers buyback/capital gains
- A tax-exempt investor is indifferent
""")

# =========================================================
elif menu == "Signalling Theory":
    st.header("📡 Signalling Theory of Dividends")
    st.markdown("""
## Dividends as Signals

In reality, managers have **inside information** that investors don't.
Dividend changes signal this private information.

## Key Signals

| Action | Signal | Market Reaction |
|---|---|---|
| **Dividend increase** | Strong future earnings; management confidence | ✅ Stock price rises 2-4% |
| **Dividend cut** | Earnings difficulty; capital need | ❌ Stock price falls 8-15% |
| **Initiation of dividend** | Firm now mature; excess cash | ✅ Positive |
| **Omission of dividend** | Financial distress | ❌ Very negative |
| **Special dividend** | Extraordinary profits; one-time | ✅ Positive (but signals lack of regular opportunity) |
| **Buyback announcement** | Undervalued + excess cash | ✅ Stock rises 5-10% |

## Why Dividends Signal More Reliably than Announcements

1. **Costly signal:** Cutting dividends later is very painful (stock crash)
2. **Repeat signal:** Sustained dividend = sustained performance
3. **Commitment device:** Board commits to regular payouts

## Information Content Hypothesis

$$\\text{Dividend Increase} \\rightarrow \\text{Signal of Higher Permanent Earnings}$$

$$\\text{Price Reaction} \\propto \\text{Surprise in Dividend Change}$$
""")

    st.subheader("📊 Signal Strength Calculator")
    col1, col2 = st.columns(2)
    with col1:
        old_dps_sig = st.number_input("Previous DPS (₹)", value=15.0)
        new_dps_sig = st.number_input("New DPS (₹)", value=20.0)
        share_price_sig = st.number_input("Share Price (₹)", value=400.0)
    with col2:
        div_change_pct = (new_dps_sig - old_dps_sig) / old_dps_sig * 100
        expected_stock_reaction = div_change_pct * 0.3  # approx 30% of div change

        st.metric("Dividend Change", pct(div_change_pct))
        st.metric("Estimated Stock Reaction", pct(expected_stock_reaction))
        st.metric("Estimated New Price", currency(share_price_sig * (1 + expected_stock_reaction/100)))

    if new_dps_sig > old_dps_sig:
        st.success(f"✅ Dividend INCREASE of {round(div_change_pct,1)}% → Positive signal → Stock likely rises ~{round(abs(expected_stock_reaction),1)}%")
    elif new_dps_sig < old_dps_sig:
        st.error(f"❌ Dividend CUT of {round(abs(div_change_pct),1)}% → Negative signal → Stock likely falls {round(abs(expected_stock_reaction*2),1)}%")
    else:
        st.info("Dividend unchanged — neutral signal")

# =========================================================
elif menu == "Share Buyback (Repurchase)":
    st.header("🔄 Share Buyback (Repurchase)")
    st.markdown("""
## What is a Share Buyback?

A **buyback** is when a company repurchases its own shares from the market.
It returns cash to shareholders WITHOUT paying a dividend.

## Methods of Buyback

| Method | How | India |
|---|---|---|
| **Open Market** | Buy from stock exchange over time | Most flexible; no premium |
| **Tender Offer** | Fixed price offer to all shareholders | Premium; faster; all or nothing |
| **Dutch Auction** | Shareholders bid; firm picks lowest price that fills quantity | Price discovery |

## Buyback Formula — EPS Impact

$$EPS_{new} = \\frac{\\text{Net Income}}{\\text{Shares After Buyback}}$$

$$P_{new} \\approx EPS_{new} \\times P/E_{current}$$
""")

    col1, col2, col3 = st.columns(3)
    with col1:
        net_income_bb = st.number_input("Net Income (₹ Cr)", value=1000.0)
        pre_shares_bb = st.number_input("Pre-buyback Shares (Cr)", value=100.0)
        buyback_price = st.number_input("Buyback Price (₹)", value=550.0)
    with col2:
        buyback_amount = st.number_input("Buyback Amount (₹ Cr)", value=500.0)
        pe_ratio = st.number_input("Current P/E Ratio", value=20.0)
    with col3:
        cmp_bb = st.number_input("Current Market Price (₹)", value=500.0)

    shares_repurchased = buyback_amount * 1e7 / buyback_price / 1e7  # in Cr
    post_shares_bb = pre_shares_bb - shares_repurchased
    eps_before = net_income_bb / pre_shares_bb
    eps_after = net_income_bb / post_shares_bb if post_shares_bb > 0 else 0
    price_after = eps_after * pe_ratio
    eps_accretion = (eps_after - eps_before) / eps_before * 100

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Shares Repurchased (Cr)", round(shares_repurchased, 4))
    col2.metric("EPS Before", f"₹{round(eps_before,4)}")
    col3.metric("EPS After", f"₹{round(eps_after,4)}")
    col4.metric("EPS Accretion", pct(eps_accretion))

    if price_after > cmp_bb:
        st.success(f"✅ New theoretical price = ₹{round(price_after,2)} (EPS accretion at same P/E)")
    else:
        st.warning(f"Price change depends on market reaction: ₹{round(price_after,2)}")

    st.subheader("📊 EPS Accretion Analysis")
    buyback_range = np.arange(0, net_income_bb*0.8, 50)
    eps_range = [net_income_bb/(pre_shares_bb - b*1e7/buyback_price/1e7)
                 for b in buyback_range]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=buyback_range, y=eps_range, mode='lines',
                             name='EPS after buyback', line=dict(color='#174EA6', width=2)))
    fig.add_hline(y=eps_before, line_dash="dash", line_color="red",
                  annotation_text=f"Current EPS ₹{round(eps_before,2)}")
    fig.update_layout(title="EPS vs Buyback Amount",
                      xaxis_title="Buyback Amount (₹ Cr)", yaxis_title="EPS (₹)")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("India Buyback Tax (Section 115QA)")
    st.warning("""
**India Buyback Tax:**
- Company pays **20% + surcharge + cess** on distributed income (buyback price - issue price)
- Introduced in 2013; extended to listed companies in 2019
- Shareholders: No tax (exempt)
- Effective tax = ~23.3% for companies

This makes buybacks LESS tax-efficient than before but still preferred by HNI investors
who would pay 30%+ dividend tax in their hands.
""")

# =========================================================
elif menu == "Buyback vs Dividend":
    st.header("⚖️ Buyback vs Dividend")
    st.markdown("""
## Key Comparison
""")

    comp_df = pd.DataFrame({
        "Feature": [
            "Cash Outflow", "Tax (Company)", "Tax (Investor)", "EPS Impact",
            "Shares Outstanding", "Signal", "Flexibility",
            "SEBI Regulation", "Frequency", "Best when",
        ],
        "Cash Dividend": [
            "Yes", "None (post DDT)", "Slab rate (up to 30%+)",
            "No direct impact", "Unchanged",
            "Confidence in earnings",
            "Recurring — hard to cut",
            "Companies Act + SEBI LODR",
            "Regular / Interim / Special",
            "Stable earnings; income investors"
        ],
        "Share Buyback": [
            "Yes", "20% + surcharge on spread",
            "Exempt (company pays tax)",
            "Rises (fewer shares)",
            "Decreases",
            "Undervaluation / excess cash",
            "One-time; flexible",
            "SEBI Buyback Regulations 2018",
            "Max 25% of paid-up capital/year",
            "Volatile earnings; growth investors"
        ]
    })
    st.table(comp_df)

    st.subheader("🔢 After-tax Cash Comparison")
    col1, col2 = st.columns(2)
    with col1:
        cash_payout = st.number_input("Total Cash to Return (₹ Cr)", value=100.0)
        company_tax_bb = st.number_input("Buyback Tax Rate (%)", value=23.3)
        investor_div_tax = st.number_input("Investor Dividend Tax Rate (%)", value=30.0)
    with col2:
        st.markdown("**After-tax Analysis:**")

    # Dividend: Investor gets cash × (1 - slab rate)
    investor_after_div = cash_payout * (1 - investor_div_tax/100)
    # Buyback: Company pays tax; investor gets full amount (tax-free)
    company_tax_amount = cash_payout * company_tax_bb/100
    investor_after_bb = cash_payout  # no investor tax

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Dividend — After-tax for investor (₹ Cr)", round(investor_after_div,2))
        st.metric("Dividend — Tax paid by investor", f"₹{round(cash_payout-investor_after_div,2)} Cr")
    with col2:
        st.metric("Buyback — Investor receives (tax-free) (₹ Cr)", round(investor_after_bb,2))
        st.metric("Buyback — Tax paid by company", f"₹{round(company_tax_amount,2)} Cr")

    if investor_after_bb > investor_after_div:
        st.success(f"✅ Buyback is more efficient for investors: ₹{round(investor_after_bb-investor_after_div,2)} Cr more")
    else:
        st.info("Dividend is more efficient for this investor's tax bracket")

# =========================================================
elif menu == "Bonus Shares & Stock Split":
    st.header("🎁 Bonus Shares & Stock Splits")
    st.markdown("""
## Bonus Shares (Stock Dividend)
Free additional shares to existing holders. Reserves → Paid-up capital.

## Stock Split
Face value is reduced; shares outstanding increase proportionally.

## Key Differences
| Feature | Bonus Shares | Stock Split |
|---|---|---|
| Face value | Unchanged | Reduced (e.g., ₹10 → ₹5) |
| Paid-up capital | Increases | Unchanged |
| Reserves | Reduced (transferred) | Unchanged |
| Share price | Falls proportionally | Falls proportionally |
| Shareholder wealth | No change | No change |
| Accounting entry | Dr Reserves → Cr Paid-up Capital | Dr Share Capital → Cr Share Capital (reclassify) |
""")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Bonus Issue Calculator")
        cmp_bon = st.number_input("CMP (₹)", value=1000.0, key="bon_cmp")
        p_bon = st.number_input("Bonus ratio p (new per q existing)", value=1.0)
        q_bon = st.number_input("Existing shares q", value=2.0)
        shares_bon = st.number_input("Total shares (Lakh)", value=100.0)

        ex_bon = cmp_bon * q_bon / (p_bon + q_bon)
        new_shares_bon = shares_bon * p_bon / q_bon

        st.metric("Ex-Bonus Price", currency(ex_bon))
        st.metric("New shares issued (Lakh)", round(new_shares_bon, 2))
        st.info(f"Shareholder with 200 shares gets {int(200*p_bon/q_bon)} new shares; holds {int(200*(1+p_bon/q_bon))} at ₹{round(ex_bon,2)}")

    with col2:
        st.subheader("Stock Split Calculator")
        cmp_sp = st.number_input("CMP (₹)", value=2000.0, key="sp_cmp")
        fv_before = st.number_input("Face Value Before (₹)", value=10.0)
        fv_after = st.number_input("Face Value After (₹)", value=2.0)
        shares_sp = st.number_input("Total shares before split (Lakh)", value=50.0)

        split_ratio = fv_before / fv_after
        new_cmp_sp = cmp_sp / split_ratio
        new_shares_sp = shares_sp * split_ratio

        st.metric("Split Ratio", f"{int(split_ratio)}:1")
        st.metric("New CMP", currency(new_cmp_sp))
        st.metric("New Shares (Lakh)", round(new_shares_sp, 2))
        st.success(f"1 share of ₹{fv_before} face value → {int(split_ratio)} shares of ₹{fv_after} face value")

# =========================================================
elif menu == "Tax & Dividend Policy":
    st.header("💼 Tax Considerations in Payout Policy")
    st.markdown("""
## India Tax Framework for Dividends (Post Budget 2020)

### Pre-April 2020: Dividend Distribution Tax (DDT)
- Company paid DDT @ ~20.5% (effective)
- Dividend was **tax-free in hands of shareholders**

### Post-April 2020: DDT Abolished
- **Dividend taxed in shareholders' hands** at their slab rate
- Company: **No DDT**
- Shareholders must include dividend in total income → pay tax at applicable slab

| Shareholder | Tax on Dividend |
|---|---|
| Individual (up to ₹10L income) | 20-30% slab |
| HNI (₹50L+ income) | 30% + 37% surcharge = ~42.7% effective |
| Indian Domestic Company | 22% flat |
| FII/Foreign Investor | 20% + surcharge (subject to DTAA) |
| PF/EPF/Charitable Trust | Nil (exempt) |

### Buyback Tax (Section 115QA)
- Listed companies: 20% + 12% surcharge + 4% cess = **23.3%** on (buyback price - issue price)
- Shareholders: Amount received on buyback is **EXEMPT**
""")

    st.subheader("🔢 Dividend Tax Calculator (Individual Investor)")
    col1, col2 = st.columns(2)
    with col1:
        dividend_received = st.number_input("Total Dividend Received (₹)", value=100000.0)
        other_income = st.number_input("Other Taxable Income (₹)", value=1500000.0)
    with col2:
        total_income = other_income + dividend_received

        if total_income <= 500000:
            tax_rate = 5.0
        elif total_income <= 1000000:
            tax_rate = 20.0
        else:
            tax_rate = 30.0

        surcharge = 0.0
        if total_income > 5000000:
            surcharge = 37.0 if total_income > 20000000 else 25.0 if total_income > 10000000 else 15.0 if total_income > 5000000 else 10.0
        elif total_income > 5000000:
            surcharge = 10.0

        effective_tax = tax_rate * (1 + surcharge/100) * 1.04  # include cess
        tax_on_div = dividend_received * effective_tax / 100

    col1, col2, col3 = st.columns(3)
    col1.metric("Tax Slab Rate", pct(tax_rate))
    col2.metric("Effective Tax Rate (with surcharge+cess)", pct(effective_tax))
    col3.metric("Tax Payable on Dividend", currency(tax_on_div))
    st.metric("Net Dividend After Tax", currency(dividend_received - tax_on_div))

# =========================================================
elif menu == "Payout Policy in India":
    st.header("🇮🇳 Payout Policy in Indian Markets")
    st.markdown("""
## Indian Regulatory Framework

| Regulation | Key Requirement |
|---|---|
| Companies Act 2013 (Sec 123) | Declare dividend only from profits; transfer to reserve if < 10% payout |
| SEBI LODR 2015 | Top 500 listed firms must disclose dividend distribution policy |
| IBBI | Restrictions on dividends during insolvency |
| RBI (Banks) | Dividend payout limited; prior approval required if CET1 < threshold |

## Sector-wise Payout Patterns
""")

    sector_data = pd.DataFrame({
        "Sector": ["IT Services", "FMCG", "Banking", "Infrastructure", "Metals",
                   "Pharma", "PSU Companies", "Startups/New-Age"],
        "Typical Payout": ["40-70%", "60-90%", "20-35%", "5-20%", "15-35%",
                            "20-40%", "30-50%", "0%"],
        "Form": ["Cash + Buyback", "Cash", "Cash", "Minimal", "Cash",
                 "Cash", "Cash (mandated)", "None (growth phase)"],
        "Notable Companies": [
            "TCS: ~90% (incl special+buyback)",
            "HUL: ~100% payout typically",
            "HDFC Bank: ~20% (growth retention)",
            "L&T: low but rising",
            "Tata Steel: cyclical",
            "Sun Pharma: moderate",
            "Coal India, NTPC: 40-50%",
            "Zomato, Paytm: zero"
        ]
    })
    st.table(sector_data)

    st.subheader("TCS — India's Most Generous Dividend Payer")
    st.info("""
**Tata Consultancy Services (TCS):**
- Returns 80-100%+ of free cash flow to shareholders annually
- Mix of: Regular dividend + Special dividend + Buybacks
- FY24: Total payout ~₹43,000 Crore (₹1,17/share regular + ₹18 special + ₹17,000Cr buyback)
- Policy: Return all excess cash since business is capital-light
- Promoter (Tata Sons) benefits from high dividends (dividend income to holding company)
""")

    st.subheader("PSU Dividend Policy")
    st.warning("""
**PSU Dividend Policy (DIPAM Guidelines):**
- Government mandates PSUs pay minimum 30% of PAT OR 5% of Net Worth (whichever is higher)
- Government revenue depends on dividends from PSUs (ONGC, Coal India, NTPC, etc.)
- PSU dividends are a key source of non-tax revenue for government of India
- RBI pays dividend to Government of India (₹2.11 lakh crore in FY2024!)
""")

# =========================================================
elif menu == "Corporate Governance & Payout":
    st.header("🏛️ Corporate Governance & Payout Policy")
    st.markdown("""
## Agency Theory and Payout Policy

**Jensen (1986) — Free Cash Flow Hypothesis:**
> Firms with excess free cash flow tend to waste it on empire-building.
> Dividends and buybacks **discipline** management by returning cash.

| Agency Problem | How Payout Helps |
|---|---|
| Managers overspend on capex | Dividend forces external financing → market scrutiny |
| Managers hoard cash | Buybacks reduce cash available for wasteful spending |
| Promoter entrenchment (India) | Minority investors demand dividends to monetise |
| Debt overhang | High payout can reduce debt capacity |

## SEBI Dividend Distribution Policy (LODR 2015)

Listed companies (top 500 by market cap) must disclose:
1. Factors considered for dividend decision
2. Circumstances when dividend may not be declared
3. Utilisation of retained earnings
4. Parameters for different dividend levels
5. Internal/External financial factors affecting dividend

## Corporate Governance Best Practices
""")

    practices = [
        "**Clear dividend policy:** Disclose target payout ratio and form of payout",
        "**Dividend continuity:** Avoid cutting dividends unless essential (reputational damage)",
        "**Buyback transparency:** Disclose buyback utilisation and timeline",
        "**Related party check:** Ensure promoter dividend taking doesn't disadvantage others",
        "**Board independence:** Dividend recommendation should not be solely promoter-driven",
        "**Cash flow alignment:** Dividends should align with FCF not just reported profits",
    ]
    for p in practices:
        st.markdown(f"- {p}")

# =========================================================
elif menu == "Step-by-Step Solver":
    st.header("🧠 Step-by-Step Solver")

    problem = st.selectbox("Choose Problem", [
        "Walter's Model — Find Stock Price",
        "Gordon's Model — Find Stock Price",
        "Residual Dividend",
        "Lintner's Model — Next Dividend",
        "EPS Impact of Buyback",
        "TERP after Rights + Dividend",
    ])

    if problem == "Walter's Model — Find Stock Price":
        eps = st.number_input("EPS (₹)", value=10.0)
        dps = st.number_input("DPS (₹)", value=4.0)
        r = st.number_input("r (%)", value=15.0)
        ke = st.number_input("Ke (%)", value=12.0)

        st.write("**Step 1: Formula**")
        st.latex(r"P = \frac{D + (r/Ke)(E-D)}{Ke}")
        step2 = f"r/Ke = {r}/{ke} = {round(r/ke,4)}"
        st.write(f"**Step 2:** {step2}")
        num = dps + (r/ke)*(eps-dps)
        p = num / (ke/100)
        st.latex(f"P = \\frac{{{dps} + {round(r/ke,4)} \\times ({eps}-{dps})}}{{{ke/100}}} = \\frac{{{round(num,4)}}}{{{ke/100}}} = {round(p,4)}")
        st.success(f"Price = ₹{round(p,4)}")

    elif problem == "Gordon's Model — Find Stock Price":
        eps = st.number_input("EPS (₹)", value=10.0, key="gs_e")
        b = st.number_input("Retention Ratio b", value=0.4)
        r = st.number_input("r (%)", value=15.0, key="gs_r")
        ke = st.number_input("Ke (%)", value=12.0, key="gs_ke")

        g = b*r
        if ke > g:
            p = eps*(1-b)/(ke/100 - g/100)
            st.write(f"**Step 1:** g = b×r = {b}×{r} = {g}%")
            st.write(f"**Step 2:** D = E(1-b) = {eps}×{1-b} = {eps*(1-b)}")
            st.latex(f"P = \\frac{{{eps*(1-b)}}}{{{ke/100}-{g/100}}} = {round(p,4)}")
            st.success(f"Price = ₹{round(p,4)}")
        else:
            st.error("Ke must be > g = br")

    elif problem == "Residual Dividend":
        ni = st.number_input("Net Income (₹ Cr)", value=500.0)
        capex = st.number_input("Capital Budget (₹ Cr)", value=400.0)
        eq_ratio = st.number_input("Target Equity Ratio", value=0.6)

        eq_needed = eq_ratio * capex
        div = max(0, ni - eq_needed)
        st.write("**Step 1:** Equity needed = Target Equity Ratio × Capital Budget")
        st.latex(f"Equity Needed = {eq_ratio} \\times {capex} = {eq_needed}")
        st.write("**Step 2:** Residual Dividend = Net Income − Equity Needed")
        st.success(f"Dividend = max(0, {ni} − {eq_needed}) = ₹{round(div,2)} Cr")

    elif problem == "Lintner's Model — Next Dividend":
        prev_d = st.number_input("Previous DPS D(t-1) (₹)", value=8.0)
        curr_eps = st.number_input("Current EPS E(t) (₹)", value=25.0)
        target_pr = st.number_input("Target Payout Ratio (%)", value=40.0)
        soa = st.number_input("Speed of Adjustment", value=0.4)

        target_d = target_pr/100 * curr_eps
        delta = soa * (target_d - prev_d)
        new_d = prev_d + delta

        st.write("**Step 1:** Target DPS = Target Payout × EPS")
        st.latex(f"D^* = {target_pr/100} \\times {curr_eps} = {target_d}")
        st.write("**Step 2:** Change = SOA × (D* − D(t-1))")
        st.latex(f"\\Delta D = {soa} \\times ({target_d} - {prev_d}) = {round(delta,4)}")
        st.write("**Step 3:** New DPS = D(t-1) + ΔD")
        st.success(f"D(t) = {prev_d} + {round(delta,4)} = ₹{round(new_d,4)}")

    elif problem == "EPS Impact of Buyback":
        ni = st.number_input("Net Income (₹ Cr)", value=1000.0, key="bb_ni")
        pre_sh = st.number_input("Pre-buyback Shares (Cr)", value=100.0)
        bb_amt = st.number_input("Buyback Amount (₹ Cr)", value=500.0)
        bb_price = st.number_input("Buyback Price (₹)", value=500.0)

        sh_repurchased = bb_amt * 1e7 / bb_price / 1e7
        post_sh = pre_sh - sh_repurchased
        eps_before = ni / pre_sh
        eps_after = ni / post_sh

        st.write("**Step 1:** Shares repurchased = Amount / Price")
        st.latex(f"Shares = {bb_amt} Cr / {bb_price} = {round(sh_repurchased,4)} Cr shares")
        st.write(f"**Step 2:** Post-buyback shares = {pre_sh} − {round(sh_repurchased,4)} = {round(post_sh,4)} Cr")
        st.write("**Step 3:** New EPS = Net Income / Post shares")
        st.success(f"EPS: ₹{round(eps_before,4)} → ₹{round(eps_after,4)} (accretion: {round((eps_after-eps_before)/eps_before*100,2)}%)")

    elif problem == "TERP after Rights + Dividend":
        cmp = st.number_input("CMP (₹)", value=500.0, key="terp_c")
        ip = st.number_input("Rights Issue Price (₹)", value=300.0)
        n = st.number_input("n (existing shares per right)", value=4.0)
        m = st.number_input("m (new rights shares)", value=1.0)
        d = st.number_input("Dividend paid before rights (₹)", value=10.0)

        cmp_ex_div = cmp - d
        terp = (n*cmp_ex_div + m*ip)/(n+m)
        st.write("**Step 1:** Ex-dividend price")
        st.latex(f"P_{{ex-div}} = {cmp} - {d} = {cmp_ex_div}")
        st.write("**Step 2:** TERP on ex-dividend basis")
        st.success(f"TERP = ({n}×{cmp_ex_div}+{m}×{ip})/({n}+{m}) = ₹{round(terp,4)}")

# =========================================================
elif menu == "AI Hint System":
    st.header("🤖 AI Hint System")

    problems_h = {
        "Walter's Model": {
            "q": "EPS=₹10, DPS=₹4, r=15%, Ke=12%. Find stock price using Walter's Model.",
            "correct": (4 + (15/12)*(10-4)) / 0.12,
            "hints": ["P = [D + (r/Ke)(E-D)] / Ke",
                      "r/Ke = 15/12 = 1.25",
                      "Numerator = 4 + 1.25×6 = 11.5; P = 11.5/0.12"],
            "formula": r"P = \frac{4 + 1.25 \times 6}{0.12} = \frac{11.5}{0.12}"
        },
        "Gordon's Model": {
            "q": "EPS=₹10, b=0.4, r=15%, Ke=12%. Find price using Gordon's Model.",
            "correct": 10*0.6/(0.12-0.4*0.15),
            "hints": ["g = br = 0.4×15 = 6%", "D = E(1-b) = 10×0.6 = ₹6", "P = D/(Ke-g) = 6/(0.12-0.06)"],
            "formula": r"P = \frac{10 \times 0.6}{0.12 - 0.06} = \frac{6}{0.06} = 100"
        },
        "Lintner's Model": {
            "q": "D(t-1)=₹8, EPS=₹25, Target payout=40%, SOA=0.4. Find D(t).",
            "correct": 8 + 0.4*(0.4*25-8),
            "hints": ["Target D* = 0.4×25 = ₹10",
                      "ΔD = SOA×(D*-D(t-1)) = 0.4×(10-8) = 0.8",
                      "D(t) = 8 + 0.8 = ₹8.8"],
            "formula": r"D_t = 8 + 0.4(10-8) = 8 + 0.8 = 8.8"
        }
    }

    sel = st.selectbox("Choose Problem", list(problems_h.keys()))
    prob = problems_h[sel]
    st.markdown(f"**Problem:** {prob['q']}")
    ans = st.number_input("Your Answer", value=0.0, key="pp_hint_ans")
    if st.button("Check Answer"):
        correct = prob["correct"]
        if abs(ans - correct) < abs(correct)*0.02:
            st.success(f"✅ Correct! = {round(correct,4)}")
            st.balloons()
        else:
            st.error(f"❌ Use hints below.")
    for i, h in enumerate(prob["hints"], 1):
        if st.checkbox(f"Hint {i}", key=f"pph_{sel}_{i}"):
            st.info(f"💡 {h}")
    if st.checkbox("Show Solution", key=f"pps_{sel}"):
        st.latex(prob["formula"])

# =========================================================
elif menu == "Quiz Engine":
    st.header("📝 Payout Policy Quiz Engine")

    difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
    if "pp_quiz_gen" not in st.session_state or st.button("🔄 New Question"):
        if difficulty == "Beginner":
            st.session_state.pp_eps = random.choice([8,10,12,15])
            st.session_state.pp_dps = random.choice([3,4,5])
            st.session_state.pp_r = random.choice([12,15,18])
            st.session_state.pp_ke = random.choice([10,12])
            st.session_state.pp_type = "walter"
        elif difficulty == "Intermediate":
            st.session_state.pp_eps2 = random.choice([8,10,12])
            st.session_state.pp_b = random.choice([0.3,0.4,0.5])
            st.session_state.pp_r2 = random.choice([12,15,18])
            st.session_state.pp_ke2 = random.choice([10,12])
            st.session_state.pp_type = "gordon"
        else:
            st.session_state.pp_d0 = random.choice([6,8,10])
            st.session_state.pp_eps3 = random.choice([20,25,30])
            st.session_state.pp_tp = random.choice([40,50])
            st.session_state.pp_soa = random.choice([0.3,0.4,0.5])
            st.session_state.pp_type = "lintner"
        st.session_state.pp_quiz_gen = True

    qtype = st.session_state.pp_type
    if qtype == "walter":
        eps=st.session_state.pp_eps; dps=st.session_state.pp_dps
        r=st.session_state.pp_r; ke=st.session_state.pp_ke
        correct = (dps+(r/ke)*(eps-dps))/(ke/100)
        st.markdown(f"**Find stock price (Walter's Model):**\nEPS=₹{eps}, DPS=₹{dps}, r={r}%, Ke={ke}%")
    elif qtype == "gordon":
        eps=st.session_state.pp_eps2; b=st.session_state.pp_b
        r=st.session_state.pp_r2; ke=st.session_state.pp_ke2
        g=b*r
        correct = eps*(1-b)/(ke/100-g/100) if ke > g else 0
        st.markdown(f"**Find stock price (Gordon's Model):**\nEPS=₹{eps}, b={b}, r={r}%, Ke={ke}%")
    else:
        d0=st.session_state.pp_d0; eps=st.session_state.pp_eps3
        tp=st.session_state.pp_tp; soa=st.session_state.pp_soa
        target=tp/100*eps
        correct = d0 + soa*(target-d0)
        st.markdown(f"**Find D(t) (Lintner's Model):**\nD(t-1)=₹{d0}, EPS=₹{eps}, Target Payout={tp}%, SOA={soa}")

    ans = st.number_input("Your Answer", value=0.0, key="pp_quiz_ans")
    if st.button("Submit"):
        if abs(ans-correct) < max(0.5, abs(correct)*0.02):
            st.success(f"✅ Correct! = {round(correct,4)}")
            st.balloons()
        else:
            st.error(f"❌ Answer = {round(correct,4)}")

# =========================================================
elif menu == "Excel Formula Trainer":
    st.header("📊 Excel Formula Trainer")

    problems_ex = {
        "Walter's Price": {"desc":"EPS=₹10,DPS=₹4,r=15%,Ke=12%","fn":"=","answer":"=(4+(15/12)*(10-4))/0.12","hint":"=(D+(r/Ke)*(E-D))/Ke"},
        "Gordon's Price": {"desc":"EPS=₹10,b=0.4,r=15%,Ke=12%","fn":"=","answer":"=(10*0.6)/(0.12-0.4*0.15)","hint":"=E*(1-b)/(Ke-b*r)"},
        "Dividend Yield": {"desc":"DPS=₹20,CMP=₹500","fn":"=","answer":"=20/500*100","hint":"=DPS/CMP*100"},
        "Payout Ratio": {"desc":"DPS=₹20,EPS=₹50","fn":"=","answer":"=20/50*100","hint":"=DPS/EPS*100"},
        "Lintner DPS": {"desc":"D(t-1)=₹8,EPS=₹25,Target=40%,SOA=0.4","fn":"=","answer":"=8+0.4*(0.4*25-8)","hint":"=D_prev+SOA*(TargetPayout*EPS-D_prev)"},
        "EPS after Buyback": {"desc":"NetIncome=₹1000Cr,SharesPre=100Cr,BBAmount=₹500Cr,BBPrice=₹500","fn":"=","answer":"=1000/(100-500/500)","hint":"=NetIncome/(PreShares - BBAmount/BBPrice)"},
    }

    sel = st.selectbox("Choose Problem", list(problems_ex.keys()))
    prob = problems_ex[sel]
    st.markdown(f"**Problem:** {prob['desc']}")
    st.info(f"💡 Hint: `{prob['hint']}`")
    user_inp = st.text_input("Enter Excel Formula")
    if st.button("Validate"):
        if user_inp.startswith("="):
            st.success(f"✅ Reference: `{prob['answer']}`")
        else:
            st.error("Start with =")
    if st.checkbox("Show Answer"):
        st.code(prob["answer"], language="excel")

# =========================================================
elif menu == "Formula Cheat Sheet":
    st.header("📘 Payout Policy — Formula Cheat Sheet")
    formulas = """
PAYOUT POLICY — COMPLETE FORMULA REFERENCE
==========================================

──────────────────────────────────────────────
DIVIDEND METRICS
──────────────────────────────────────────────
1. Dividend Payout Ratio
   DPR = DPS / EPS × 100

2. Dividend Yield
   DY = DPS / Market Price × 100

3. Retention Ratio (Ploughback)
   b = 1 − DPR = (EPS − DPS) / EPS

4. Dividend on Face Value
   = DPS / Face Value × 100

──────────────────────────────────────────────
MM DIVIDEND IRRELEVANCE (1961)
──────────────────────────────────────────────
5. MM Price Formula
   P0 = (D1 + P1) / (1 + Ke)

6. P1 from P0
   P1 = P0(1 + Ke) − D1

──────────────────────────────────────────────
WALTER'S MODEL (1956)
──────────────────────────────────────────────
7. Walter's Price Formula
   P = [D + (r/Ke)(E − D)] / Ke
   r > Ke: Retain all (P is maximised at D=0)
   r < Ke: Pay all (P is maximised at D=E)
   r = Ke: Dividend irrelevant

──────────────────────────────────────────────
GORDON'S GROWTH MODEL (1962)
──────────────────────────────────────────────
8. Gordon's Price Formula
   P = E(1-b) / (Ke − br)
   g = br = sustainable growth rate

9. Gordon DDM (equivalent)
   P0 = D1 / (Ke − g)
   Ke must be > g

──────────────────────────────────────────────
RESIDUAL DIVIDEND POLICY
──────────────────────────────────────────────
10. Residual Dividend
    Dividend = Max(0, Net Income − Target Equity × Capital Budget)
    Target Equity = (1 − Target D/V) = Equity Ratio

──────────────────────────────────────────────
LINTNER'S MODEL (1956)
──────────────────────────────────────────────
11. Target Dividend
    D* = Target Payout Ratio × EPS(t)

12. Dividend Adjustment
    ΔD(t) = SOA × (D* − D(t-1))
    D(t) = D(t-1) + ΔD(t)

──────────────────────────────────────────────
SHARE BUYBACK
──────────────────────────────────────────────
13. Shares Repurchased
    Shares = Buyback Amount / Buyback Price

14. Post-buyback EPS
    EPS(new) = Net Income / (Shares − Repurchased)

15. EPS Accretion %
    = (EPS(new) − EPS(old)) / EPS(old) × 100

──────────────────────────────────────────────
KEY RULES TO REMEMBER
──────────────────────────────────────────────
- Walter: r > Ke → zero payout optimal; r < Ke → 100% payout optimal
- Gordon: Same conclusion as Walter (r vs Ke comparison)
- MM: Total return = Ke × P0 regardless of dividend (in perfect markets)
- Lintner: Firms smooth dividends; SOA typically 0.3-0.5
- Buyback: EPS always rises (fewer shares, same earnings)
- Residual: Dividends vary with investment opportunities
- TERP = (n×CMP + m×Issue Price)/(n+m) — not affected by dividend
- Gordon requires Ke > g = br (denominator must be positive)
- Walter requires r ≠ Ke for dividend policy to matter
==========================================
"""
    st.text_area("Formula Reference", formulas, height=700)
    st.download_button("📥 Download", data=formulas, file_name="Payout_Policy_Formulas.txt")

# =========================================================
elif menu == "Common Student Mistakes":
    st.header("⚠️ Common Student Mistakes")

    mistakes = pd.DataFrame({
        "Mistake": [
            "Walter's formula — dividing by Ke% instead of Ke decimal",
            "Gordon's formula — using % instead of decimal for Ke and g",
            "Gordon with g ≥ Ke (undefined — model breaks)",
            "Confusing r and Ke in Walter's decision rule",
            "Lintner — forgetting to multiply SOA correctly",
            "MM irrelevance — thinking dividends don't matter at all in practice",
            "EPS always falls after dividend",
            "Buyback always benefits shareholders",
            "Residual dividend = zero if no capex",
            "Dividend yield = DPS/Face Value (WRONG)",
        ],
        "Correct Approach": [
            "Walter P = [D+(r/Ke)(E-D)]/Ke where Ke is in decimal (0.12 not 12)",
            "P = E(1-b)/(Ke-g) where Ke=0.12, g=0.06 (both decimals)",
            "Gordon requires Ke > g strictly. If g≥Ke, price is undefined (infinite growth assumed)",
            "r > Ke: retain (firm reinvests better). r < Ke: pay out (shareholders reinvest better)",
            "ΔD = SOA × (Target DPS − Previous DPS). Get Target DPS = Target% × EPS first.",
            "MM is theoretical. In practice: signalling, taxes, agency costs make dividends matter.",
            "EPS is unaffected by dividend payment (earnings don't change; shares don't change).",
            "If buyback price > intrinsic value, remaining shareholders are HURT not helped.",
            "Residual = NI − Equity needed for capex. If NI > equity needed, pay the residual.",
            "Dividend yield = DPS / MARKET PRICE × 100. Face value is for dividend % calculation.",
        ]
    })
    st.table(mistakes)

# =========================================================
elif menu == "Advanced Quiz Bank":
    st.header("📝 Advanced Quiz Bank")

    level = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])

    if level == "Beginner":
        st.markdown("""
**Problem:** EPS=₹12, DPS=₹5, r=18%, Ke=12%.
(a) Find price using Walter's Model
(b) Is this a growth/normal/declining firm?
(c) What is the optimal dividend policy?
""")
        eps=12;dps=5;r=18;ke=12
        p=(dps+(r/ke)*(eps-dps))/(ke/100)
        c1,c2=st.columns(2)
        c1.number_input("(a) Price (₹)",value=0.0,step=0.01,key="aqb_beg_p")
        choice=c2.radio("(b) Firm type:",["Growth (r>Ke)","Normal (r=Ke)","Declining (r<Ke)"])
        opt=st.radio("(c) Optimal policy:",["Pay zero dividend","Irrelevant","Pay 100% as dividend"])
        if st.button("Evaluate",key="beg_btn"):
            a1=st.session_state.aqb_beg_p
            correct_firm="Growth (r>Ke)"
            correct_opt="Pay zero dividend"
            if abs(a1-p)<0.5 and choice==correct_firm and opt==correct_opt:
                st.success(f"✅ P=₹{round(p,2)}, Growth firm, Zero dividend optimal")
                st.balloons()
            else:
                st.error(f"P=₹{round(p,2)} | Growth firm (r>{ke}%) | Zero dividend maximises P")

    elif level == "Intermediate":
        st.markdown("""
**Problem:** Net Income=₹800Cr, Capital Budget=₹600Cr, Target D/V=0.4 (equity ratio=0.6).

(a) Equity needed from retained earnings
(b) Residual dividend (₹ Cr)
(c) Payout ratio (%)
""")
        ni=800;cb=600;er=0.6
        eq_needed=er*cb
        div=max(0,ni-eq_needed)
        pout=div/ni*100
        c1,c2,c3=st.columns(3)
        c1.number_input("(a) Equity Needed (₹Cr)",value=0.0,step=1.0,key="aqb_int_en")
        c2.number_input("(b) Residual Dividend (₹Cr)",value=0.0,step=1.0,key="aqb_int_div")
        c3.number_input("(c) Payout Ratio (%)",value=0.0,step=0.01,key="aqb_int_po")
        if st.button("Evaluate",key="int_btn"):
            a1=st.session_state.aqb_int_en;a2=st.session_state.aqb_int_div;a3=st.session_state.aqb_int_po
            if all([abs(a1-eq_needed)<1,abs(a2-div)<1,abs(a3-pout)<0.1]):
                st.success(f"✅ Equity={eq_needed}Cr, Dividend={div}Cr, Payout={round(pout,2)}%")
                st.balloons()
            else:
                st.error(f"Equity Needed={eq_needed}Cr | Div={div}Cr | Payout={round(pout,2)}%")

    elif level == "Advanced":
        st.markdown("""
**Problem:** Company buyback:
- Net Income=₹2,000Cr, Pre-buyback shares=200Cr
- Buyback: ₹1,000Cr at ₹500/share; Current P/E=15x

(a) Shares repurchased
(b) Post-buyback EPS
(c) New theoretical price (EPS × P/E)
(d) Is this EPS accretive?
""")
        ni=2000;pre_sh=200;bb_amt=1000;bb_price=500;pe=15
        sh_rep=bb_amt*1e7/bb_price/1e7
        post_sh=pre_sh-sh_rep
        eps_b=ni/pre_sh;eps_a=ni/post_sh
        new_p=eps_a*pe
        c1,c2,c3,c4=st.columns(4)
        c1.number_input("(a) Shares Repurchased (Cr)",value=0.0,step=0.01,key="aqb_adv_sr")
        c2.number_input("(b) New EPS (₹)",value=0.0,step=0.01,key="aqb_adv_eps")
        c3.number_input("(c) New Price (₹)",value=0.0,step=0.01,key="aqb_adv_p")
        choice=c4.radio("(d) EPS Accretive?",["Yes","No"])
        if st.button("Evaluate",key="adv_btn"):
            a1=st.session_state.aqb_adv_sr;a2=st.session_state.aqb_adv_eps
            a3=st.session_state.aqb_adv_p
            if all([abs(a1-sh_rep)<0.05,abs(a2-eps_a)<0.05,abs(a3-new_p)<0.5,choice=="Yes"]):
                st.success(f"✅ Repurchased={round(sh_rep,2)}Cr, EPS=₹{round(eps_a,2)}, P=₹{round(new_p,2)}, Accretive")
                st.balloons()
            else:
                st.error(f"Repurchased={round(sh_rep,2)}Cr | EPS=₹{round(eps_a,2)} | P=₹{round(new_p,2)} | Accretive=Yes")

# =========================================================
elif menu == "Progress Tracker":
    st.header("📈 Progress Tracker")
    if "pp_completed" not in st.session_state: st.session_state.pp_completed=[]
    if "pp_scores" not in st.session_state: st.session_state.pp_scores=[]

    all_modules=["Types of Dividends","MM Dividend Irrelevance","Walter's Model",
                 "Gordon's Growth Model","Residual Dividend Policy","Stable vs Constant Payout",
                 "Lintner's Model","Clientele Effect","Signalling Theory",
                 "Share Buyback (Repurchase)","Buyback vs Dividend",
                 "Bonus Shares & Stock Split","Tax & Dividend Policy",
                 "Payout Policy in India","Corporate Governance & Payout"]

    selected=st.multiselect("Mark completed:",all_modules,default=st.session_state.pp_completed)
    st.session_state.pp_completed=selected

    col1,col2=st.columns(2)
    with col1:
        topic=st.selectbox("Quiz Topic",["MM Theory","Walter/Gordon","Residual/Lintner","Buyback","Policy"])
    with col2:
        score=st.number_input("Score (%)",0,100,75,key="pp_score_inp")
    if st.button("Log Score"):
        st.session_state.pp_scores.append({"topic":topic,"score":score})
        st.success("Logged!")

    n_done=len(selected);n_total=len(all_modules)
    st.metric("Modules Completed",f"{n_done}/{n_total}")
    st.progress(n_done/n_total)
    if st.session_state.pp_scores:
        avg=sum(s["score"] for s in st.session_state.pp_scores)/len(st.session_state.pp_scores)
        st.metric("Average Score",f"{round(avg,1)}%")
    if n_done==n_total:
        st.success("🏆 All modules complete!")
        st.balloons()

# =========================================================
elif menu == "Case-Based Learning":
    st.header("📚 Case Study: TCS Payout Policy — India's Dividend Champion")
    st.markdown("""
## Background

**Tata Consultancy Services (TCS)** is India's most valuable company and one of
the most generous with shareholder returns. It represents best-in-class payout policy.

---
## Why TCS Pays So Much
""")
    col1,col2=st.columns(2)
    with col1:
        st.info("""
**Business Model:**
- Asset-light IT services
- Minimal capex requirement
- High FCF conversion (~95% of PAT)
- No significant acquisition strategy
- Growing organically
        """)
    with col2:
        st.success("""
**Shareholder Mix:**
- Tata Sons: ~72% (needs dividend income)
- FIIs: ~12% (prefer total return)
- DIIs: ~6%
- Public: ~10%
- High promoter holding → needs cash flow
        """)

    st.subheader("FY2024 Payout Breakdown")
    data_tcs = pd.DataFrame({
        "Component": ["Regular Dividend", "Special Dividend", "Buyback", "Total Return"],
        "Amount (₹ Cr)": [18000, 8000, 17000, 43000],
        "Per Share (approx)": ["₹49", "₹18", "₹17000Cr", "~₹117+"],
    })
    st.table(data_tcs)

    fig = go.Figure(go.Pie(
        labels=["Regular Dividend","Special Dividend","Buyback"],
        values=[18000,8000,17000],
        hole=0.4
    ))
    fig.update_layout(title="TCS FY24 Payout Mix")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Analysis using Payout Models")
    net_income_tcs = 46099  # FY24 PAT in Cr
    dps_tcs = 49 + 18  # regular + special
    eps_tcs = 126  # approx
    payout_r = (dps_tcs)/eps_tcs*100
    ke_tcs = 7 + 0.7*6  # Rf=7%, Beta=0.7, ERP=6%
    g_tcs = 8.0
    p_ddm = dps_tcs*(1+g_tcs/100)*100/(ke_tcs/100-g_tcs/100) if ke_tcs > g_tcs else 0

    col1,col2,col3=st.columns(3)
    col1.metric("Payout Ratio (Cash Div only)",pct(payout_r))
    col2.metric("Ke (CAPM)",pct(ke_tcs))
    col3.metric("Gordon DDM Price (approx)",currency(p_ddm))

    st.subheader("Key Lessons from TCS")
    lessons=[
        "**Asset-light firms can sustain high payouts** — TCS has minimal reinvestment needs",
        "**Mix of dividend + buyback** optimises different investor preferences",
        "**Promoter incentive:** Tata Sons relies on TCS dividends as a key income source",
        "**Signalling:** Consistent/growing dividends signal sustainable earnings",
        "**Special dividend:** Used for extraordinary cash build-up in strong years",
        "**Buyback:** Tax-efficient return for HNI investors (no dividend tax in their hands)",
        "**Gordon Model applies:** High FCF, stable growth → high payout sustainable",
    ]
    for l in lessons:
        st.markdown(f"- {l}")
