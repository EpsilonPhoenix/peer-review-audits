import json, subprocess, sys, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_2c179f0c796e/data/papers/10_1007_s10551_019_04177_w_c9d4f4fd02")
paper_text = (root/"parsed/paper.md").read_text(encoding="utf-8")

script1 = r'''import math
# Table 1 sample means (ROA mean 0.069) and Table 2 printed coefficients.
# A regression with an intercept estimated on the stated 520 observations
# must reproduce the sample mean of ROA when evaluated at sample means.
means = {
    "ESG": 59.624, "E": 53.688, "S": 61.158, "G": 66.189,
    "Lev": 3.937, "LogSales": 3.449, "GDP": 3.017,
    "C1": 0.471, "C2": 0.173, "C3": 0.115, "C4": 0.202,
    "S21": 0.096, "S22": 0.115, "S23": 0.058, "S31": 0.221,
    "S44": 0.212, "S48": 0.048,
}
roa_mean = 0.069
models = {
    "I":   {"const": 0.120, "S21": -0.006, "S22": -0.020, "S23": -0.056, "S31": -0.087, "S44": -0.027, "S48": -0.016, "C1": -0.127, "C2": -0.026, "C3": -0.043, "C4": -0.076, "LogSales": 0.045, "Lev": -0.009, "GDP": 0.123, "ESG": -0.001},
    "II":  {"const": -0.261, "S21": -0.002, "S22": -0.024, "S23": -0.055, "S31": -0.080, "S44": -0.026, "S48": -0.020, "C1": -0.134, "C2": -0.029, "C3": -0.051, "C4": -0.082, "LogSales": 0.045, "Lev": -0.009, "GDP": 0.128, "E": -0.001},
    "III": {"const": -0.208, "S21": -0.015, "S22": -0.025, "S23": -0.064, "S31": -0.096, "S44": -0.037, "S48": -0.030, "C1": -0.133, "C2": -0.025, "C3": -0.046, "C4": -0.080, "LogSales": 0.043, "Lev": -0.008, "GDP": 0.124, "S": -0.004},
    "IV":  {"const": -0.270, "S21": -0.006, "S22": -0.021, "S23": -0.057, "S31": -0.079, "S44": -0.026, "S48": -0.020, "C1": 0.152, "C2": -0.034, "C3": -0.056, "C4": -0.095, "LogSales": 0.041, "Lev": -0.009, "GDP": 0.135, "G": -0.000},
}
for name, m in models.items():
    pred = m["const"] + sum(coef * means[k] for k, coef in m.items() if k != "const")
    # Rounding allowance: every printed coefficient to 3 decimals (+-0.0005),
    # every printed mean to 3 decimals (+-0.0005), ROA mean in [0.0685, 0.0695].
    half = 0.0005 + sum(0.0005 * abs(means[k]) for k in m if k != "const")
    half += sum(abs(coef) * 0.0005 for k, coef in m.items() if k != "const")
    lo, hi = pred - half, pred + half
    contains = lo <= roa_mean + 0.0005 and hi >= roa_mean - 0.0005
    print(f"Model {name}: predicted_at_means={pred:.4f} interval=[{lo:.4f}, {hi:.4f}] contains_ROA_mean_0.069={contains}")
'''

script2 = r'''import math
# Table 1 printed correlations with variables 1-10 (ROA, ESG, E, S, G, Lev,
# LogSales, GDP, Slack, GID) for country rows 13-17 and sector rows 18-22.
rows = {
    "13 C3 (mean 0.115)":  [-0.054, 0.082, 0.063, 0.057, 0.087, -0.090, 0.011, -0.055, -0.053, 0.259],
    "18 S23 (mean 0.058)": [-0.054, 0.082, 0.063, 0.057, 0.087, -0.090, 0.011, -0.055, -0.053, 0.259],
    "14 C4 (mean 0.202)":  [-0.174, -0.222, -0.066, -0.380, -0.109, -0.184, 0.045, 0.146, 0.143, 0.166],
    "19 S31 (mean 0.221)": [-0.174, -0.222, -0.066, -0.380, -0.109, -0.184, 0.045, 0.146, 0.143, 0.166],
    "15 C5 (mean 0.038)":  [0.122, 0.119, 0.138, 0.013, 0.122, -0.080, 0.252, 0.017, -0.071, -0.115],
    "20 S44 (mean 0.212)": [0.122, 0.119, 0.138, 0.013, 0.122, -0.080, 0.252, 0.017, -0.071, -0.115],
    "16 S21 (mean 0.096)": [0.005, 0.138, 0.102, 0.061, 0.181, -0.031, -0.073, 0.060, -0.075, 0.042],
    "21 S48 (mean 0.048)": [0.005, 0.138, 0.102, 0.061, 0.181, -0.031, -0.073, 0.060, -0.075, 0.042],
    "17 S22 (mean 0.115)": [-0.164, -0.118, -0.200, 0.204, -0.359, 0.637, -0.038, -0.173, -0.104, -0.121],
    "22 S52 (mean 0.192)": [-0.164, -0.118, -0.200, 0.204, -0.359, 0.637, -0.038, -0.173, -0.104, -0.121],
}
pairs = [("13 C3 (mean 0.115)", "18 S23 (mean 0.058)"), ("14 C4 (mean 0.202)", "19 S31 (mean 0.221)"),
         ("15 C5 (mean 0.038)", "20 S44 (mean 0.212)"), ("16 S21 (mean 0.096)", "21 S48 (mean 0.048)"),
         ("17 S22 (mean 0.115)", "22 S52 (mean 0.192)")]
total = 0
for a, b in pairs:
    matches = sum(1 for x, y in zip(rows[a], rows[b]) if x == y)
    total += matches
    print(f"{a} vs {b}: identical printed correlations {matches}/10")
print(f"Total identical: {total}/50")
# Country dummies are mutually exclusive (one headquarters country; printed
# means sum to 0.999), so corr(p,q) must equal -sqrt(pq/((1-p)(1-q))).
cmeans = {"C1": 0.471, "C2": 0.173, "C3": 0.115, "C4": 0.202, "C5": 0.038}
cobs = {("C1", "C2"): -0.118, ("C1", "C3"): -0.081, ("C1", "C4"): -0.174, ("C1", "C5"): -0.169,
        ("C2", "C3"): -0.089, ("C2", "C4"): -0.192, ("C2", "C5"): -0.187,
        ("C3", "C4"): -0.132, ("C3", "C5"): -0.128, ("C4", "C5"): -0.276}
maxdiff = 0.0
for (a, b), obs in cobs.items():
    exp = -math.sqrt(cmeans[a] * cmeans[b] / ((1 - cmeans[a]) * (1 - cmeans[b])))
    maxdiff = max(maxdiff, abs(obs - exp))
    print(f"{a}-{b}: printed={obs:.3f} required_for_mutually_exclusive={exp:.3f} diff={abs(obs-exp):.3f}")
print(f"Largest country-correlation discrepancy: {maxdiff:.3f}")
print(f"Printed sector means sum: {0.096+0.115+0.058+0.221+0.212+0.048+0.192:.3f} (text sector shares sum to 1.000)")
'''

script3 = r'''import math
# Printed coefficient, standard error and claimed stars (Table 2: * p<0.05,
# ** p<0.01, *** p<0.001, two-sided). t_max uses the rounding most favourable
# to the claim: (|coef|+0.0005)/(se-0.0005). If t_max is below the threshold,
# the claimed stars are impossible however the unrounded values are rounded.
thr = {1: 1.960, 2: 2.576, 3: 3.291}
cases = [
    ("Table 2 Model I S21", -0.006, 0.029, 2),
    ("Table 2 Model II S21", -0.002, 0.029, 1),
    ("Table 2 Model IV C1", 0.152, 0.094, 1),
    ("Table 3 Model VI S31", -0.004, 0.014, 3),
    ("Table 3 Model VI S48", 0.008, 0.024, 1),
    ("Table 3 Model VII LogSales", 0.041, 0.014, 3),
    ("Table 4 Model 9 Lev", -0.009, 0.006, 3),
    ("Table 4 Model 12 LogSales", 0.040, 0.013, 3),
    ("Table 4 Model 10 GID", 0.021, 0.012, 1),
]
for label, coef, se, stars in cases:
    t_point = abs(coef) / se
    t_max = (abs(coef) + 0.0005) / (se - 0.0005)
    p_at_tmax = math.erfc(t_max / math.sqrt(2))
    print(f"{label}: coef={coef} se={se} stars={stars} t={t_point:.3f} t_max_after_rounding={t_max:.3f} threshold={thr[stars]:.3f} smallest_possible_p={p_at_tmax:.4f} impossible={t_max < thr[stars]}")
'''

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        print(p.stderr)
        raise SystemExit("script failed")
    return p.stdout

out1, out2, out3 = run(script1), run(script2), run(script3)
print(out1); print(out2); print(out3)

def anchor(q, loc, kind="table"):
    assert q in paper_text, f"ANCHOR NOT IN PAPER: {q!r}"
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Table 2 coefficients are inconsistent with Table 1 means and the stated sample size",
        "headline": "Table 2's printed coefficients do not add up to the sample's average return on assets",
        "impact_tier": "major",
        "claim_ids": ["C1", "C2"],
        "direction": "weakens",
        "summary": "Table 2 reports regressions estimated on 520 firm-years whose average return on assets (ROA) is 0.069 in Table 1. Any regression with an intercept fitted to that sample must reproduce 0.069 when the printed coefficients are evaluated at the Table 1 sample means. Model II does so (0.070), but Model I gives 0.435, Model III gives -0.089 and Model IV gives 0.253. The gaps are far larger than can be explained by rounding of the printed three-decimal coefficients and means. At least one printed number in each of Models I, III and IV is therefore wrong - for example the unusually precise constant in Model I or the sign-flipped Brazil (C1) coefficient in Model IV - so the size and reliability of the headline ESG effects in those models cannot be verified from the table as printed.",
        "anchors": [
            anchor("0.120 (0.051)*", "Table 2, Model I constant"),
            anchor("− 0.001 (0.000)**", "Table 2, Model I ESG score row"),
            anchor("− 0.261 (0.184)", "Table 2, Model II constant (the model that does reproduce the mean)"),
            anchor("− 0.004 (0.000)**", "Table 2, Model III S score row"),
            anchor("0.152 (0.094)*", "Table 2, Model IV C1 row, printed with a positive sign unlike Models I-III"),
            anchor("− 0.000 (0.000)*", "Table 2, Model IV G score row"),
            anchor("Number of observations (n) = 520; number of groups (multilatinas) = 104", "Table 2 footnote"),
            anchor("0.069", "Table 1, ROA mean"),
        ],
        "math_or_logic_trace": "For an intercept model estimated by ordinary least squares, pooled estimation or balanced-panel random-effects GLS on the stated sample, the intercept first-order condition implies that residuals sum to zero, so the fitted value at the sample means of all regressors equals the sample mean of ROA, 0.069. Evaluating the printed Table 2 coefficients at the printed Table 1 means gives Model I 0.4348, Model II 0.0704, Model III -0.0887 and Model IV 0.2531. Allowing every coefficient and mean its full three-decimal rounding interval (+-0.0005 each) gives intervals of roughly [0.40, 0.47], [0.04, 0.10], [-0.13, -0.05] and [0.21, 0.29] respectively. Only Model II (and, in extended checks, Model XI) contains 0.069; Models I, III and IV exclude it by 0.33, 0.12 and 0.14 or more. The printed coefficient sets for I, III and IV therefore cannot jointly be the estimates from the stated 520-observation sample, regardless of which individual entry was mistranscribed.",
        "verification_script": script1,
        "verification_stdout": out1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Table 1 sector correlation rows duplicate country rows, and country correlations violate the mutually-exclusive dummy formula",
        "headline": "Five sector rows in Table 1 copy the country rows above them",
        "impact_tier": "major",
        "claim_ids": [],
        "direction": "weakens",
        "summary": "In Table 1, the five sector rows for S23, S31, S44, S48 and S52 repeat the correlations of the C3, C4, C5, S21 and S22 rows exactly for the first ten variables (50 identical values), even though the sector and country variables have different means and measure different things. Sector-sector correlations in the continuation of Table 1 match the values mathematically forced for mutually exclusive sector dummies, so the duplicated first block cannot be correct for both row sets. The country rows are also impossible as printed: the five country shares sum to 0.999 and each firm has one headquarters country, which forces correlations such as -0.432 for Brazil-Chile and -0.475 for Brazil-Mexico, whereas Table 1 prints -0.118 and -0.174. The printed sector means also sum to only 0.942 and contradict the text, which gives utilities (S22) as 15.38% and transportation (S48) as 6.73% rather than the table's 11.5% and 4.8%. The descriptive statistics and the claim that correlations are low enough to rule out collinearity therefore cannot be relied on as printed.",
        "anchors": [
            anchor("13. C3 0.115 0.320 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053", "Table 1, row 13 C3, first correlations"),
            anchor("18. S23 0.058 0.233 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053", "Table 1, row 18 S23, first correlations repeating row 13"),
            anchor("− 0.118**", "Table 1, row 12 C2 correlation with C1 (printed -0.118, forced value -0.432)"),
            anchor("when a company is located in a speciic country and as 0 for", "Methods text defining the country dummy variables"),
            anchor("15.38% utilities (S22)", "Text giving sector shares, contradicting Table 1 mean 0.115 for S22"),
            anchor("6.73% transportation (S48)", "Text giving sector shares, contradicting Table 1 mean 0.048 for S48"),
            anchor("Table 1 Correlation matrix and summary statistics", "Table 1 caption"),
        ],
        "math_or_logic_trace": "Step 1 (duplication): comparing printed rows 13-17 with rows 18-22 for variables 1-10 gives 10/10 identical entries for every pair (C3=S23, C4=S31, C5=S44, S21=S48, S22=S52), 50/50 in total, despite different printed means (e.g. C3 mean 0.115 vs S23 mean 0.058). Two different binary variables cannot share all ten correlations to three decimals; one block is a copy of the other. Step 2 (forced dummy correlations): for mutually exclusive binary variables with shares p and q, the correlation is exactly -sqrt(pq/((1-p)(1-q))). The five country shares (0.471, 0.173, 0.115, 0.202, 0.038) sum to 0.999, so this formula applies. It predicts C1-C2 -0.432 (printed -0.118, discrepancy 0.314), C1-C4 -0.475 (printed -0.174, discrepancy 0.301) and C4-C5 -0.100 (printed -0.276); the largest discrepancy across the ten country pairs is 0.314. By contrast all 21 sector-sector pairs match the same formula to rounding, confirming both the formula and that the country block is wrong. Step 3 (shares): printed sector means sum to 0.942, not 1.000, and S22/S48 means (0.115/0.048) contradict the text shares (15.38%/6.73%).",
        "verification_script": script2,
        "verification_stdout": out2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "statcheck_decision_error",
        "severity": "medium",
        "title": "Significance stars in Tables 2-4 contradict coefficient to standard-error ratios",
        "headline": "Many significance stars in Tables 2 to 4 mark effects that are nowhere near significant",
        "impact_tier": "major",
        "claim_ids": ["C2", "C4"],
        "direction": "weakens",
        "summary": "The tables state that one star means p<0.05, two stars p<0.01 and three stars p<0.001. At least nine starred entries fail that test even after allowing for rounding of the printed coefficients and standard errors: for example the mining dummy in Table 2 Model I is marked ** (p<0.01) although its coefficient is only about one fifth of its standard error, the manufacturing dummy in Table 3 Model VI is marked *** although its coefficient is -0.004 with a standard error of 0.014, leverage in Table 4 Model 9 is marked *** although the ratio is 1.5, and geographic diversification in Table 4 Model 10 is marked * (and described in the text as significant at p<0.05) although the ratio is 1.75. Because mis-starred entries appear in all three regression tables, the significance labels in the paper cannot be taken at face value, including the highlighted positive diversification effect in Model 10.",
        "anchors": [
            anchor("− 0.006 (0.029)**", "Table 2, Model I S21 row"),
            anchor("− 0.002 (0.029)*", "Table 2, Model II S21 row"),
            anchor("0.152 (0.094)*", "Table 2, Model IV C1 row"),
            anchor("− 0.004 (0.014)***", "Table 3, Model VI S31 row"),
            anchor("0.008 (0.024)*", "Table 3, Model VI S48 row"),
            anchor("0.041 (0.014)***", "Table 3, Model VII LogSales row"),
            anchor("− 0.009 (0.006)***", "Table 4, Model 9 Lev row"),
            anchor("0.040 (0.013)***", "Table 4, Model 12 LogSales row"),
            anchor("0.021 (0.012)*", "Table 4, Model 10 GID row"),
            anchor("***p < 0.001; **p < 0.01; *p < 0.05", "Table 2 star legend (same thresholds in Tables 3 and 4)"),
        ],
        "math_or_logic_trace": "For each entry the implied t-ratio is coefficient divided by standard error. The script recomputes t and also t_max, the largest t obtainable after rounding the printed values in the direction most favourable to the claim, (|coef|+0.0005)/(se-0.0005). Two-sided thresholds for n=520 are approximately 1.960 (*), 2.576 (**) and 3.291 (***). Results: Table 2 Model I S21 t=0.207, t_max=0.228 < 2.576; Model II S21 t_max=0.088 < 1.960; Model IV C1 t_max=1.631 < 1.960; Table 3 Model VI S31 t_max=0.333 < 3.291 and S48 t_max=0.362 < 1.960; Model VII LogSales t_max=3.074 < 3.291; Table 4 Model 9 Lev t_max=1.727 < 3.291, Model 12 LogSales t_max=3.240 < 3.291 and Model 10 GID t_max=1.870 < 1.960. Each claimed star level is therefore impossible for every set of unrounded values consistent with the printed table, not merely unlikely at the point estimates.",
        "verification_script": script3,
        "verification_stdout": out3,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Checked every coefficient/standard-error/star combination in Tables 2, 3 and 4 against two-sided thresholds (1.96, 2.576, 3.291), allowing each printed value its full three-decimal rounding interval; nine entries remain impossible even at the most favourable rounding.",
        "Checked whether printed regression coefficients reproduce mean ROA (0.069) at Table 1 sample means, as any intercept model estimated on the stated 520 observations must; applied to Models I-IV in Table 2 (Model II passes, Models I, III and IV fail by wide margins) and cross-checked on Models V-VIII and 9-12.",
        "Checked Table 1 for duplicated correlation rows (50/50 identical entries across five row pairs), forced correlations between mutually exclusive country/sector dummies derived from Table 1 means, sector-share sums, and country/sector shares against the percentages given in the text.",
        "Checked sample arithmetic: 147 initial firms minus 24 unlisted minus 19 with insufficient data equals 104 firms, and 104 firms over 2011-2015 gives the stated 520 firm-years; five country shares sum to 0.999.",
        "Checked Table 1 correlation significance stars against n=520 critical values (about 0.086 at 5% and 0.113 at 1%); apart from the duplicated and impossible rows ticketed, thresholds are broadly consistent.",
        "Checked headline ESG, financial-slack interaction and diversification interaction terms; several are printed with standard errors of 0.000 or 0.001 (for example Table 4 ESG x GID 0.001 (0.001)*), so their rounding intervals are too wide to prove or disprove the claimed stars, and no ticket was opened on those point estimates alone.",
        "Inspected moderation Figures 2-9 visually: line slopes are qualitatively consistent with positive interaction coefficients, and no figure duplication or manipulation was ticketed.",
        "Reviewed the deterministic forensics summary (no flags) and the absence of replication files; all tickets above are internal-consistency findings from the printed tables and text, verified with standalone scripts hardcoding the printed numbers.",
    ],
}

out_path = root/"analysis/pkt_8dd9c22c8363_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print("WROTE", out_path)
