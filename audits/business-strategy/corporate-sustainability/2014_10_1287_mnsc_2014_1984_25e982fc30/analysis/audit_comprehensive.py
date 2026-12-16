import json, math, re
from pathlib import Path
from scipy import stats
import numpy as np

WS = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1287_mnsc_2014_1984_25e982fc30")

print("=" * 80)
print("AUDIT A: PANEL SAMPLE SIZE BOUNDS (N <= 180 * num_years)")
print("=" * 80)
panel_specs = [
    ("Table 4B: LT vs ST Investors", "2002-2008", 7, 830),
    ("Table 4B: LT vs ST Discussion", "2002-2008", 7, 980),
    ("Table 6B: ESG Disclosure - Bloomberg", "2005-2010", 6, 464),
    ("Table 6B: ESG Disclosure - Thomson Reuters", "2002-2010", 9, 1314),
    ("Table 6B: Nonfinancial vs Financial Discussion", "2002-2008", 7, 980),
    ("Table 6B: Sustainability report covers global activities", "2002-2010", 9, 2072),
    ("Table 6B: Social Data Integrated in Financial Reports", "2009", 1, 180),
    ("Table 6B: Environmental Data Integrated in Financial Reports", "2009", 1, 180),
    ("Table 9: SUE (Forecast Errors)", "1993-2010", 18, 2406),
    ("Table 9: %FE (Forecast Errors)", "1993-2010", 18, 2680),
]
for label, yrs, ny, n_rep in panel_specs:
    max_n = 180 * ny
    status = "OK" if n_rep <= max_n else f"IMPOSSIBLE! EXCEEDS MAX BY {n_rep - max_n} (+{(n_rep/max_n - 1)*100:.1f}%)"
    print(f"  {label:56s} | {yrs:9s} ({ny:2d}y) | max={max_n:4d} | rep N={n_rep:4d} | {status}")

print("\n" + "=" * 80)
print("AUDIT B: TABLE 7 (CARHART 4-FACTOR) & ANNUALIZED ALPHA DIFFERENCES")
print("=" * 80)
# Table 7: 1993-2010 = 18 years = 216 months
print(f"Months 1993-2010: {18*12} (Table 7 reports N=216)")
# Value-weighted: Low = 0.0059, High = 0.0096
# Equal-weighted: Low = 0.0039, High = 0.0057
a_vw_l, a_vw_h = 0.0059, 0.0096
a_ew_l, a_ew_h = 0.0039, 0.0057
print(f"VW monthly diff: {a_vw_h - a_vw_l:.4f}")
print(f"  12 * diff:                    {12*(a_vw_h - a_vw_l)*100:.2f}%")
print(f"  (1+diff)^12 - 1:              {((1+a_vw_h-a_vw_l)**12 - 1)*100:.2f}%")
print(f"  (1+a_H)^12 - (1+a_L)^12:      {((1+a_vw_h)**12 - (1+a_vw_l)**12)*100:.2f}% (Text reports 4.8%)")
print(f"EW monthly diff: {a_ew_h - a_ew_l:.4f}")
print(f"  12 * diff:                    {12*(a_ew_h - a_ew_l)*100:.2f}%")
print(f"  (1+diff)^12 - 1:              {((1+a_ew_h-a_ew_l)**12 - 1)*100:.2f}%")
print(f"  (1+a_H)^12 - (1+a_L)^12:      {((1+a_ew_h)**12 - (1+a_ew_l)**12)*100:.2f}% (Text reports 2.3%)")

# Check cumulative growth of $1 from 1993-2010 (18 years) implied by Figures 1-4 text claims:
# VW Stock: High $22.6, Low $15.4 -> CAGR = 22.6^(1/18)-1 = 18.90%, 15.4^(1/18)-1 = 16.41%, diff = 2.49%/yr
# EW Stock: High $14.3, Low $11.7 -> CAGR = 14.3^(1/18)-1 = 15.92%, 11.7^(1/18)-1 = 14.64%, diff = 1.28%/yr
print("\nImplied 18-year CAGRs from text cumulative $1 values:")
for name, vh, vl in [("VW Stock", 22.6, 15.4), ("EW Stock", 14.3, 11.7),
                     ("VW ROA", 7.1, 4.4), ("EW ROA", 3.5, 3.3),
                     ("VW ROE", 31.7, 25.7), ("EW ROE", 15.8, 9.3)]:
    ch = (vh**(1/18) - 1)*100
    cl = (vl**(1/18) - 1)*100
    print(f"  {name:10s}: High=${vh:4.1f} (CAGR={ch:5.2f}%), Low=${vl:4.1f} (CAGR={cl:5.2f}%), diff={ch-cl:+.2f}%/yr")

# WAIT A SECOND! Check monthly SD of abnormal returns reported in text (page 19):
# "Whereas the standard deviation of monthly abnormal returns is 1.43% and 1.72% on a value-weighted and equal-weighted base,
#  respectively for the High Sustainability group, the corresponding estimates for the Low Sustainability group are 1.72% and 1.79%."
# Let's check implied t-stats and p-values of Table 7 intercepts given monthly residual SD!
# SE(alpha) >= sigma_eps / sqrt(216)
print("\nTable 7 implied SE(alpha) from reported monthly abnormal return SD (N=216):")
for name, alpha, p_rep, sd in [
    ("VW Low",  0.0059, "<.0001", 0.0172),
    ("VW High", 0.0096, "<.0001", 0.0143),
    ("EW Low",  0.0039, "0.004",  0.0179),
    ("EW High", 0.0057, "<.0001", 0.0172),
]:
    se_min = sd / math.sqrt(216)
    t_approx = alpha / se_min
    p_approx = 2 * stats.t.sf(abs(t_approx), df=211)
    print(f"  {name:8s}: alpha={alpha:.4f}, sd={sd:.4f}, se~={se_min:.5f}, t~={t_approx:.2f}, p~={p_approx:.5f} (rep: {p_rep})")

# Check significance of DIFFERENCE between High and Low alphas!
# Var(alpha_H - alpha_L) = Var(alpha_H) + Var(alpha_L) - 2*rho*SD_H*SD_L
# Even at rho=0: SE_diff(VW) = sqrt(0.0143^2 + 0.0172^2)/sqrt(216) = 0.00152, t = 0.0037/0.00152 = 2.43 (p=0.016 < 0.05!)
# For EW: SE_diff(EW) at rho=0 = sqrt(0.0172^2 + 0.0179^2)/sqrt(216) = 0.00169, t = 0.0018/0.00169 = 1.07; at rho=0.6: SE=0.00107, t=1.68 (p=0.094 < 0.10!)
for label, diff, sd_h, sd_l in [("VW diff", 0.0037, 0.0143, 0.0172), ("EW diff", 0.0018, 0.0172, 0.0179)]:
    for rho in [0.0, 0.3, 0.5, 0.7]:
        se_d = math.sqrt(sd_h**2 + sd_l**2 - 2*rho*sd_h*sd_l) / math.sqrt(216)
        t_d = diff / se_d
        p_d = 2 * stats.t.sf(abs(t_d), df=211)
        print(f"  {label} (rho={rho:.1f}): SE={se_d:.5f}, t={t_d:.2f}, p={p_d:.4f}")

print("\n" + "=" * 80)
print("AUDIT C: TABLE 8 (CROSS-SECTIONAL ALPHA REGRESSION, N=180)")
print("=" * 80)
# Check Adj R-squared increase from Col 1 (32.5%) to Col 2 (35.9%) when adding 3 interactions (df_added = 3)
# Suppose k1 = 1 + S (1 High Sust + S sector dummies)
# Let's check implied partial F-stat for the 3 interactions!
for S in [9, 10, 28, 29]:
    n = 180
    df1 = n - (1 + S) - 1
    df2 = n - (1 + S + 3) - 1
    # 1 - AdjR2 = (1 - R2) * (n - 1) / df
    r2_1 = 1 - (1 - 0.325) * df1 / (n - 1)
    r2_2 = 1 - (1 - 0.359) * df2 / (n - 1)
    f_stat = ((r2_2 - r2_1) / 3) / ((1 - r2_2) / df2)
    p_f = stats.f.sf(f_stat, 3, df2)
    print(f"  S={S:2d} sectors: R2_1={r2_1:.4f}, R2_2={r2_2:.4f}, partial F(3,{df2})={f_stat:.2f}, p={p_f:.4f}")

print("\n" + "=" * 80)
print("AUDIT D: TABLE 4A vs TABLE 4B (TIME HORIZON)")
print("=" * 80)
# Table 4A: LT vs ST Investors: Low=-5.31, High=-2.29 (diff = +3.02); Table 4B coef = 3.012 (p=0.004)
# Table 4A: LT vs ST Discussion: Low=0.96, High=1.08 (diff = +0.12); Table 4B coef = 0.038 (p=0.070)
print(f"Investors diff: {-2.29 - (-5.31):.2f} vs Table 4B coef: 3.012")
print(f"Discussion diff: {1.08 - 0.96:.2f} vs Table 4B coef: 0.038")

print("\n" + "=" * 80)
print("AUDIT E: TEXT vs TABLE NUMERICAL CONSISTENCY CHECK")
print("=" * 80)
# Let's check EVERY single number cited in paper.md against the corresponding table cell!
checks = [
    ("Table 1B Total Assets High", "$8.6 billion", "8,591", "OK (8.591B -> 8.6B)"),
    ("Table 1B Total Assets Low", "$8.2 billion", "8,182", "OK (8.182B -> 8.2B)"),
    ("Table 1B ROA High/Low", "7.86% / 7.54%", "7.86 / 7.54", "EXACT"),
    ("Table 1B ROE High/Low", "11.17% / 10.89%", "11.17 / 10.89", "EXACT"),
    ("Table 1B Leverage High/Low", "56% / 57%", "0.56 / 0.57", "EXACT"),
    ("Table 1B Turnover High/Low", "1.02 / 1.05", "1.02 / 1.05", "EXACT"),
    ("Table 1B MTB High/Low", "3.44 / 3.41", "3.44 / 3.41", "EXACT"),
    ("Table 2A Board Resp", "53% / 22%", "52.7% / 21.6%", "OK (rounded)"),
    ("Table 2A Sust Comm", "41% / 15%", "40.9% / 14.7%", "OK (rounded)"),
    ("Table 2A Comp Env/Soc/Ext", "18%, 35%, 32% vs 8%, 22%, 11%", "17.6%, 35.1%, 32.4% vs 8.1%, 21.6%, 10.8%", "OK (rounded)"),
    ("Table 2B High Sust coef", "0.144, p=0.006", "0.144, p=0.006", "EXACT"),
    ("Table 3A all 11 items", "14.9/0, 31.1/2.7, 45.9/10.8, 32.4/2.7, 36.5/13.5, 18.9/2.7, 16.2/0, 36.5/8.1, 32.4/5.4, 31.1/0, 20.3/0", "exact match", "EXACT"),
    ("Table 4A Discussion", "1.08 vs 0.96", "1.08 vs 0.96", "EXACT"),
    ("Table 4A Investors", "-2.29 vs -5.31", "-2.29 vs -5.31", "EXACT"),
    ("Table 5A Employees (4 items)", "54.1/16.2, 77.4/26.3, 64.5/26.3, 95.2/89.5", "exact match", "EXACT"),
    ("Table 5B Customers text", "6.8%, 8.1%, 18.9%, 18.9%, 16.2%", "exact match", "EXACT"),
    ("Table 5C Suppliers (11 items)", "6 p<0.001, rest p<0.06", "6 at <0.001; others 0.018, 0.052, 0.039, 0.020, 0.057 (<0.06)", "EXACT"),
    ("Table 5D Assurance count", "Panel D shows 13 focal practices ... of the 11 focal items in Panel D", "13 rows in Table 5D", "MISMATCH (13 vs 11)"),
    ("Table 5D Assurance signif claim", "'The only other item that has any degree of statistical significance is ... 16.2% vs 2.7%'", "Mapping against Standards p=0.031, PLUS Internal Audits p=0.046 (13.5% vs 5.4%) + 6 items at p=0.058", "MISMATCH (ignores Internal Audits p=0.046)"),
    ("Table 6A Bloomberg ESG", "29.90% vs 17.86%", "29.90 vs 17.86", "EXACT"),
    ("Table 6A Thomson Reuters ESG", "46.38% vs 36.91%", "46.38 vs 36.91", "EXACT"),
    ("Table 6A Global sust report", "41.1% vs 8.31%", "41.4% vs 8.3%", "MISMATCH (41.1% vs 41.4%)"),
    ("Table 6A Social/Env Integrated", "25.7%/32.4% vs 5.4%/10.8%", "25.7%/32.4% vs 5.4%/10.8%", "EXACT"),
    ("Table 6A Nonfin/Fin Discussion", "0.96 vs 0.68", "0.96 vs 0.68", "EXACT"),
    ("Appendix policy count", "27 policies", "27 rows in table_19", "EXACT"),
]
for item, txt, tbl, res in checks:
    if res != "EXACT" and not res.startswith("OK"):
        print(f"  [!] {item}: text='{txt}' | table='{tbl}' -> {res}")
    else:
        print(f"  [ok] {item}: {res}")
