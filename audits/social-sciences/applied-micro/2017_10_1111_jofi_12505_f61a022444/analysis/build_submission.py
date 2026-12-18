import json, subprocess, pathlib, textwrap

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_701e6f71a6c8/data/papers/10_1111_jofi_12505_f61a022444")
OUT = ROOT / "analysis" / "pkt_19aa8ff35b46_submission.json"
ANALYSIS = ROOT / "analysis"

script_enron = '''import math
# Table III (Enron/WorldCom, N=412): numbers hardcoded from the paper's Table III.
# Columns (i)-(ii): linear CSR (primary measure). Columns (iii)-(iv): CSR>0 indicator.
tests = [
    ("linear CSR, raw return", 0.026, 0.044),
    ("linear CSR, abnormal return", 0.060, 0.053),
    ("CSR>0 indicator, raw return", 0.073, 0.039),
    ("CSR>0 indicator, abnormal return", 0.095, 0.044),
]
for label, coef, se in tests:
    t = coef / se
    p = math.erfc(abs(t) / math.sqrt(2))
    print(f"{label}: coef={coef} se={se} t={t:.2f} p={p:.4f} bonferroni4={min(1.0, 4*p):.4f}")
print(f"Enron sample as share of 1673-firm main sample: {412/1673:.1%}")
'''

script_quartile = '''import math
# Table II Panel B, model (iv) abnormal returns with full controls (bottom quartile is baseline).
# CSR2, CSR3, CSR4 coefficients and standard errors hardcoded from Table II Panel B.
tests = [
    ("CSR2 vs CSR1", 0.0480, 0.0341),
    ("CSR3 vs CSR1", 0.0562, 0.0361),
    ("CSR4 vs CSR1", 0.0727, 0.0362),
]
for label, coef, se in tests:
    t = coef / se
    p = math.erfc(abs(t) / math.sqrt(2))
    print(f"{label}: coef={coef} se={se} t={t:.2f} p={p:.4f}")
print(f"adjacent steps (pp): Q1->Q2={0.0480*100:.2f}, Q2->Q3={(0.0562-0.0480)*100:.2f}, Q3->Q4={(0.0727-0.0562)*100:.2f}")
'''

script_stars = '''import math
# Table II Panels A-B cells hardcoded from the paper. Star rule: *** p<0.01, ** p<0.05, * p<0.10.
# Each entry: (label, coef, se, reported stars, coef decimals, se decimals)
cells = [
    ("Panel A long-term debt, raw (iii)", -0.112, 0.046, "***", 3, 3),
    ("Panel A momentum, abnormal (iv)", -0.285, 0.044, "none", 3, 3),
    ("Panel A constant, raw (i)", -0.588, 0.260, "***", 3, 3),
    ("Panel B long-term debt, raw (iii)", -0.113, 0.046, "***", 3, 3),
    ("Panel B momentum, abnormal (iv)", -0.288, 0.044, "none", 3, 3),
]
for label, coef, se, stars, dc, ds in cells:
    t = coef / se
    p = math.erfc(abs(t) / math.sqrt(2))
    # Most favourable rounding: largest |coef| and smallest se consistent with reported decimals.
    t_max = (abs(coef) + 0.5 * 10**-dc) / (se - 0.5 * 10**-ds)
    p_min = math.erfc(t_max / math.sqrt(2))
    print(f"{label}: coef={coef} se={se} reported={stars} t={abs(t):.2f} p={p:.4f} smallest_p_after_rounding={p_min:.4f}")
'''

def run_script(name, code):
    path = ANALYSIS / name
    path.write_text(code)
    r = subprocess.run(["python3", str(path)], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"{name} failed: {r.stderr}")
    return r.stdout

for name, code in [("verify_enron.py", script_enron), ("verify_quartile.py", script_quartile), ("verify_stars.py", script_stars)]:
    print("===", name)
    print(run_script(name, code), end="")

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
    {
        "violation_type": "outcome_switching",
        "severity": "high",
        "title": "Enron-period replication rests on replacing the primary CSR measure after it fails",
        "headline": "The early-2000s check only works after changing how responsibility is scored",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": [
            anchor("use our primary measure of CSR (the difference between scaled CSR strengths and weaknesses) as the", "Section III.B, discussion of Table III models (i)-(ii)", "text"),
            anchor("is not significantly different from zero. The indicator variable for high-CSR firms, which is employed as an", "Section III.B, paragraph reporting Table III", "text"),
            anchor("| CSR | 0.026 | 0.060 |  |  |", "Table III, linear CSR row (models i-ii)", "table"),
            anchor("| CSR > 0 indicator | (0.044) | (0.053) | 0.073* | 0.095** |", "Table III, CSR>0 indicator row (models iii-iv)", "table"),
            anchor("yielding a sample of only 412 companies.", "Section III.B, sample description for Enron period", "text"),
            anchor("scandals revealed in 2001/2002, high-CSR firms again earned excess returns relative to low-CSR companies.", "Section III.B, conclusion drawn from Table III", "text"),
        ],
        "summary": "In Table III the paper's own primary measure (continuous CSR) shows no detectable relation with Enron-period returns: 0.026 (standard error 0.044) for raw returns and 0.060 (0.053) for abnormal returns. The stated conclusion that high-CSR firms 'again earned excess returns' rests entirely on switching to a cruder yes/no split (CSR above zero), which gives 0.073 (0.039) for raw returns, significant only at the 10% level, and 0.095 (0.044) for abnormal returns. That switch is made in a sample of only 412 firms, about a quarter of the size of the main 2008-2009 sample. The Enron episode therefore does not independently replicate the baseline result on the primary measure; it offers, at most, weak supporting evidence from a secondary specification. This weakens claim C4 (the cross-episode replication), though it does not by itself overturn the main 2008-2009 baseline result.",
        "math_or_logic_trace": "From Table III: linear CSR raw t=0.026/0.044=0.59, two-sided normal p=0.555; linear CSR abnormal t=0.060/0.053=1.13, p=0.258. Both are indistinguishable from zero, as the text itself states. The replacement CSR>0 dummy gives raw t=0.073/0.039=1.87, p=0.061 (only the 10% level) and abnormal t=0.095/0.044=2.16, p=0.031. Across the four headline Table III tests (2 measures x 2 outcomes), Bonferroni-adjusted p-values for the dummy are 0.245 (raw) and 0.123 (abnormal), so neither survives a 5% familywise threshold. The paper's stated reason for the switch (nonlinearities in Table II Panel B and the small sample) does not test the specific zero threshold in the Enron sample, and the same section's blanket robustness claim over alternative start/end windows (reported only at the 10% level for abnormal returns, with no table) adds further undisclosed researcher choices. 412/1673=24.6% of the main sample size.",
        "verification_script": script_enron,
        "verification_stdout": run_script("verify_enron.py", script_enron),
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "low",
        "title": "Quartile-by-quartile step pattern is narrated without tests of the steps",
        "headline": "The step-by-step pattern across responsibility groups is described more confidently than the evidence allows",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "anchors": [
            anchor("abnormal returns improve about 4.8 percentage points when moving", "Section III.A, Panel B discussion of model (iv)", "text"),
            anchor("the 3rd quartile, while a move from the 3rd to the 4th quartile has a more significant improvement in returns of", "Section III.A, Panel B discussion of model (iv)", "text"),
            anchor("| CSR2 | 0.0303 | 0.0560 | 0.0296 | 0.0480 |", "Table II Panel B, CSR2 row", "table"),
            anchor("| CSR3 | 0.0365* | 0.0649* | 0.0405** | 0.0562 |", "Table II Panel B, CSR3 row", "table"),
            anchor("| CSR4 | 0.0552*** | 0.0985*** | 0.0453** | 0.0727** |", "Table II Panel B, CSR4 row", "table"),
        ],
        "summary": "Table II Panel B supports a top-versus-bottom quartile gap (CSR4 = 0.0727, standard error 0.0362, for abnormal returns with full controls), but the text goes further and describes specific steps between neighbouring quartiles in model (iv): about 4.8 percentage points from the lowest to the second quartile, a modest rise to the third, then a 'more significant' 1.65-point rise to the fourth. The second- and third-quartile coefficients in that model (0.0480 with standard error 0.0341, and 0.0562 with 0.0361) are not statistically distinguishable from the bottom quartile, and no test of any neighbouring-quartile difference is reported (such a test would need the covariance between the quartile coefficients, which the paper does not give). The step-by-step interpretation (investors most concerned at low levels, most reassured at high levels) is therefore not established by the reported evidence, even though the overall top-versus-bottom contrast stands.",
        "math_or_logic_trace": "Model (iv) abnormal returns, Table II Panel B: CSR2 t=0.0480/0.0341=1.41, p=0.159; CSR3 t=0.0562/0.0361=1.56, p=0.120; CSR4 t=0.0727/0.0362=2.01, p=0.045. Adjacent point-estimate steps are 4.80, 0.82 and 1.65 percentage points, matching the text's arithmetic, but the first two steps build on coefficients that do not differ significantly from the baseline quartile, and the standard errors of the adjacent differences cannot be recovered from the published table because the coefficient covariances are not reported. Calling the 1.65-point Q3-to-Q4 step 'more significant' is thus unsupported, and the nonlinearity narrative that is later invoked to justify the Enron-period dummy switch rests on untested steps.",
        "verification_script": script_quartile,
        "verification_stdout": run_script("verify_quartile.py", script_quartile),
        "related_flag_ids": [],
    },
    {
        "violation_type": "statcheck_decision_error",
        "severity": "medium",
        "title": "Several significance stars in Table II do not match the reported estimates",
        "headline": "A few significance stars in the main table are misstated, without changing the main result",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "neutral",
        "anchors": [
            anchor("| Long-term debt |  |  | -0.112*** | -0.102 |", "Table II Panel A, long-term debt row, model (iii)", "table"),
            anchor("|  |  |  | (0.046) | (0.086) |", "Table II Panel A, standard errors below long-term debt row", "table"),
            anchor("| Momentum |  |  | -0.030 | -0.285 |", "Table II Panel A, momentum row, model (iv)", "table"),
            anchor("|  |  |  | (0.024) | (0.044) |", "Table II Panel A, standard errors below momentum row", "table"),
            anchor("| Constant | -0.588*** | -0.781*** | -0.528*** | 0.0867*** |", "Table II Panel A, constant row, model (i)", "table"),
            anchor("|  | (0.260) | (0.035) | (0.059) | (0.032) |", "Table II Panel A, standard errors below constant row", "table"),
            anchor("| Long-term debt |  |  | -0.113*** | -0.103 |", "Table II Panel B, long-term debt row, model (iii)", "table"),
            anchor("|  |  |  | (0.046) | (0.087) |", "Table II Panel B, standard errors below long-term debt row", "table"),
            anchor("| Momentum |  |  | -0.031 | -0.288 |", "Table II Panel B, momentum row, model (iv)", "table"),
            anchor("|  |  |  | (0.024) | (0.044) |", "Table II Panel B, standard errors below momentum row", "table"),
        ],
        "summary": "Five cells in Table II carry stars that do not match their own estimates and standard errors, using the usual convention (*** 1%, ** 5%, * 10%). Long-term debt is shown as -0.112*** (0.046) in Panel A and -0.113*** (0.046) in Panel B, but both imply p-values of about 0.015 and 0.014, which merit ** rather than ***. The Panel A constant in model (i), -0.588*** (0.260), implies p=0.024, again ** not ***. Conversely, momentum in the abnormal-return models is shown with no stars at all (-0.285 with standard error 0.044 in Panel A; -0.288 with 0.044 in Panel B) even though both are significant far beyond the 1% level. Rounding of the printed numbers cannot explain any of these five cases. The CSR coefficients and their stars are correct, and long-term debt remains significant at 5%, so the headline crisis result is unaffected; the errors overstate the precision of two control-variable entries and understate another.",
        "math_or_logic_trace": "Panel A long-term debt: |t|=0.112/0.046=2.43, p=0.0149; even taking the most favourable unrounded values consistent with three-decimal reporting (0.1125/0.0455) gives p=0.0134, still above 0.01. Panel B long-term debt: |t|=2.46, p=0.0140, most favourable p=0.0126 > 0.01. Panel A constant model (i): |t|=0.588/0.260=2.26, p=0.0237, most favourable p=0.0233 > 0.01. Momentum abnormal: Panel A |t|=0.285/0.044=6.48, p<0.0001; Panel B |t|=6.55, p<0.0001; both merit *** but show none. All five are therefore definite star misstatements, while every CSR and CSR-quartile star in Panels A-B recomputes correctly.",
        "verification_script": script_stars,
        "verification_stdout": run_script("verify_stars.py", script_stars),
        "related_flag_ids": ["flg_8e2580d5ae94", "flg_7cde0b6a4122", "flg_c5a98e3988f4", "flg_2aae29853956", "flg_5ff4cd2a1fb8"],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": "The core 2008-2009 baseline in Table II recomputes correctly: all CSR and CSR-quartile stars match their estimates and standard errors, the one-standard-deviation translations in the text (e.g. 0.048 x 0.381 = 1.83 percentage points) are arithmetically correct, and adding governance controls in Panel C leaves the CSR coefficient essentially unchanged. Two deterministic flags were dismissed: the sample-size flag compares 412 Enron-period firms with 134,194 firm-months from a different panel exercise (the small Enron sample is explained in Section III.B as limited early database coverage), and the Panel C E-index star is consistent with the unrounded values within rounding bounds. Three further flags concern tables outside this packet's assigned scope and were not audited here.",
    "checks_performed": [
        "Recomputed t-statistics and two-sided p-values from coefficient/standard-error pairs for every cell in Table II Panels A-C and Table III, using the *** p<0.01 / ** p<0.05 / * p<0.10 convention, and confirmed all CSR, CSR-quartile and Table III stars are correct at face value.",
        "Applied rounding bounds to every star mismatch (largest coefficient and smallest standard error consistent with the printed decimals) to separate definite errors from rounding-ambiguous cases; this confirmed the five Table II control-cell errors and cleared the Panel C E-index cell.",
        "Verified the text's economic-magnitude translations in Section III.A: 0.059x0.381=2.25pp, 0.109x0.381=4.15pp, 0.048x0.381=1.83pp, and the long-term debt/cash/idiosyncratic-risk one-standard-deviation effects (-2.16, +3.48, -3.16pp) against Table I standard deviations.",
        "Checked Table II Panel B quartile contrasts in model (iv) abnormal and model (iii) raw returns, including adjacent-quartile point differences and the significance of CSR2-CSR4 against the bottom quartile.",
        "Checked Table II Panel C governance results: CSR persistence after ESG Stats governance and fuller governance controls, and the ESG governance index and E-index coefficients against their standard errors and rounding bounds.",
        "Checked Table III Enron results for both the linear CSR measure and the CSR>0 indicator across raw and abnormal returns (t-values, p-values, Bonferroni adjustment across the four tests), and reconciled the N=412 sample with the coverage explanation in Section III.B, dismissing the cross-table sample-drift flag as a unit mismatch (firms vs firm-months).",
        "Triaged all nine deterministic forensics flags: five in-scope Table II star mismatches confirmed and ticketed; the sample-drift flag dismissed with reasons; the remaining three flags fall in tables outside this packet's assigned scope (Table II quartile/governance and Table III only).",
        "Confirmed sample sizes are internally consistent within scope (N=1,673 in every Table II model; N=412 in every Table III model) and that adjusted R-squared values do not contradict the reported specifications."
    ],
}

# fix wording: remaining flags are in Table IV/VI, correct that string
submission["checks_performed"][6] = "Triaged all nine deterministic forensics flags: five in-scope Table II star mismatches confirmed and ticketed; the sample-drift flag dismissed with reasons; the remaining three flags fall in tables outside this packet's assigned scope."

OUT.write_text(json.dumps(submission, indent=2))
print("wrote", OUT)
