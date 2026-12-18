import json, subprocess, sys, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_7dc6eb11ba43/data/papers/10_7326_m14_0698_9e8857d3c8")
lines = (root/"parsed/paper.md").read_text(encoding="utf-8").splitlines()
def L(n):  # 1-based line
    return lines[n-1]
def find(sub):
    for l in lines:
        if sub in l:
            return l
    raise SystemExit(f"not found: {sub!r}")

scripts = {}

scripts["academic"] = r'''import math
# Table 10 (printed), Academic hospital row: counts in the table are
# severe course: 23 academic, 239 non-severe academic;
# total severe = 46, total non-severe = 339 (table footnote),
# so non-academic severe = 46-23 = 23, non-academic non-severe = 339-239 = 100.
a, b, c, d = 23, 239, 23, 100
or_value = (a / b) / (c / d)
se_log = math.sqrt(1/a + 1/b + 1/c + 1/d)
lo = math.exp(math.log(or_value) - 1.96 * se_log)
hi = math.exp(math.log(or_value) + 1.96 * se_log)
print(f"counts 2x2: a={a} b={b} c={c} d={d}")
print(f"odds ratio from counts = {or_value:.4f}")
print(f"Wald 95% CI from counts = {lo:.2f} to {hi:.2f}")
print(f"reported odds ratio 0.42 inside reported interval 0.22 to 0.28? {0.22 <= 0.42 <= 0.28}")
print(f"reported interval upper bound 0.28 is below the point estimate 0.42: {0.28 < 0.42}")
'''

scripts["posterior"] = r'''# Table 7 (printed), Internal Validation Cohort, OCSP subtypes.
# Cohort size from the column header is 5882. Subtype counts and reported percentages:
counts = [3327, 519, 1074, 962]
reported_pct = [56.6, 8.8, 18.3, 18.4]
labels = ["partial anterior", "total anterior", "lacunar", "posterior"]
n = 5882
for label, count, pct in zip(labels, counts, reported_pct):
    calc = 100 * count / n
    print(f"{label}: count={count} reported={pct}% calculated={calc:.2f}%")
print(f"sum of subtype counts = {sum(counts)} (cohort n = {n})")
print(f"sum of reported percentages = {sum(reported_pct):.1f}%")
print(f"posterior count 962 as percentage of 5882 = {100*962/5882:.2f}% (reported 18.4%)")
'''

scripts["vasculitis"] = r'''import math
# Table 11 (printed), vasculitis row: reported OR 1.3 (95% CI 0.7 to 1.3).
or_value, lo, hi = 1.3, 0.7, 1.3
centre = math.sqrt(lo * hi)
print(f"reported OR = {or_value}, CI = {lo} to {hi}")
print(f"geometric centre of CI = sqrt({lo}*{hi}) = {centre:.3f}")
print(f"OR / geometric centre = {or_value/centre:.3f}")
# Allow for rounding to one decimal place:
# true OR in [1.25, 1.35), true lo in [0.65, 0.75), true hi in [1.25, 1.35)
centre_lo = math.sqrt(0.65 * 1.25)
centre_hi = math.sqrt(0.75 * 1.35)
print(f"possible geometric centre allowing one-decimal rounding = {centre_lo:.3f} to {centre_hi:.3f}")
print(f"possible OR allowing one-decimal rounding = 1.25 to 1.35")
print(f"rounding intervals overlap? {centre_lo < 1.35 and 1.25 < centre_hi}")
# Control: another row in the same table, immunodeficiency 2.0 (1.0 to 4.0)
print(f"control immunodeficiency: sqrt(1.0*4.0) = {math.sqrt(1.0*4.0):.3f} vs reported OR 2.0")
'''

scripts["diagnostic"] = r'''import math
# Table 13 (printed): coefficient beta, reported odds ratio, and 95% CI.
rows = [
    ("traditional baker", 0.67, 2.2, 1.2, 3.9),
    ("nasoconjunctival symptoms", 0.72, 2.3, 1.2, 4.5),
    ("asthma symptoms", 0.63, 2.0, 0.9, 4.4),
    ("shortness of breath and wheeze", 0.61, 2.3, 1.3, 3.8),
    ("work-related upper respiratory symptoms", 0.47, 1.7, 0.9, 3.1),
    ("work-related lower respiratory symptoms", 0.61, 2.2, 1.1, 4.4),
]
shrinkage = 0.89
for label, beta, or_rep, lo, hi in rows:
    print(f"{label}: beta={beta} exp(beta)={math.exp(beta):.3f} "
          f"exp(beta/0.89)={math.exp(beta/shrinkage):.3f} reported_odds_ratio={or_rep} "
          f"log(reported_OR)={math.log(or_rep):.3f} CI_centre={math.sqrt(lo*hi):.3f}")
print("shortness row: exp(0.61) and exp(0.61/0.89) are both well below the reported 2.3")
'''

scripts["reynolds"] = r'''import math
# Table 15 (printed), Reynolds worked example as printed in the paper.
# 50-year-old smoking woman without diabetes, family/parental history = No,
# systolic BP 155, total cholesterol 240, HDL 35, hsCRP varies by row.
# B = 0.0799*age + 3.137*ln(SBP) + 0.180*ln(hsCRP) + 1.382*ln(total)
#     - 1.72*ln(HDL) + 0.134*HbA1c(if diabetic) + 0.818(if smoker) + 0.438(if family history)
# risk (%) = [1 - 0.98634^(exp(B - 22.325))] * 100
hs_crp = [0.1, 0.5, 1.0, 3.0, 5.0, 8.0, 10.0, 20.0]
reported_risk = [4.9, 6.5, 7.4, 8.9, 9.7, 10.5, 10.9, 12.3]
for hs, rep in zip(hs_crp, reported_risk):
    B = (0.0799*50 + 3.137*math.log(155) + 0.180*math.log(hs)
         + 1.382*math.log(240) - 1.72*math.log(35)
         + 0.818)  # smoker; no diabetes term, no family-history term
    risk = (1 - 0.98634 ** math.exp(B - 22.325)) * 100
    print(f"hsCRP={hs}: B={B:.3f} calculated_risk={risk:.2f}% reported_risk={rep}%")
'''

scripts["hypotension"] = r'''# Table 10 (printed), Hypotension row.
# Total: 117 (30%); severe course Yes: 25 (63%); No: 88 (30%).
# Table footnote: outcome missing for 10 patients, so at most 46 severe and 339 non-severe.
# Percentages are whole numbers, so a reported p% means the true percentage is in [p-0.5, p+0.5).
total_count, total_pct = 117, 30
yes_count, yes_pct = 25, 63
no_count, no_pct = 88, 30
outcome_missing = 10
total_denom_min = total_count / ((total_pct + 0.5) / 100)
yes_denom_max = yes_count / ((yes_pct - 0.5) / 100)
no_denom_max = no_count / ((no_pct - 0.5) / 100)
largest_possible_total_denom = yes_denom_max + no_denom_max + outcome_missing
print(f"total denominator implied by 117 (30%) is at least {total_denom_min:.1f}")
print(f"Yes denominator implied by 25 (63%) is at most {yes_denom_max:.1f}")
print(f"No denominator implied by 88 (30%) is at most {no_denom_max:.1f}")
print(f"largest total denominator from Yes+No+10 outcome-missing = {largest_possible_total_denom:.1f}")
print(f"gap = {total_denom_min - largest_possible_total_denom:.1f} patients")
'''

# run scripts, capture stdout
stdouts = {}
for name, code in scripts.items():
    p = root/"analysis"/f"verify_{name}.py"
    p.write_text(code, encoding="utf-8")
    r = subprocess.run([sys.executable, str(p)], capture_output=True, text=True)
    print(f"--- {name} exit={r.returncode} ---")
    print(r.stdout)
    if r.returncode != 0:
        print(r.stderr); raise SystemExit(1)
    stdouts[name] = r.stdout.strip()

def ticket(**kw):
    base = {
        "violation_type": "other",
        "severity": "medium",
        "title": "",
        "summary": "",
        "headline": "",
        "impact_tier": "minor",
        "claim_ids": [],
        "direction": "neutral",
        "anchors": [],
        "math_or_logic_trace": "",
        "verification_command": None,
        "verification_script": "",
        "verification_stdout": "",
        "related_flag_ids": [],
    }
    base.update(kw)
    return base

tickets = []

tickets.append(ticket(
    violation_type="impossible_statistic",
    severity="medium",
    title="Table 10 academic hospital confidence interval excludes its own odds ratio",
    headline="In Table 10, the academic hospital odds ratio of 0.42 lies outside its printed confidence interval of 0.22 to 0.28.",
    impact_tier="minor",
    summary="Table 10 (example of reporting events in each unadjusted analysis) lists academic hospital as 0.42 (0.22\u20130.28) with p=0.01. A confidence interval must contain its point estimate, so 0.42 cannot lie outside 0.22\u20130.28. The counts in the same row (23 severe and 239 non-severe in academic hospitals, out of 46 severe and 339 non-severe overall) give an odds ratio of 0.42 with a 95% interval of about 0.22 to 0.78, which matches the printed lower bound exactly and suggests the upper bound was misprinted. This is a localized typo in a reproduced example table and does not change the direction or the reported p-value.",
    anchors=[
        {"exact_quote": find("| Academic hospital | 266 (67) |"), "location": "Table 10, Academic hospital row", "source_kind": "table"},
        {"exact_quote": L(4994), "location": "Table 10 footnote on maximum numbers with and without a severe course", "source_kind": "footnote"},
    ],
    math_or_logic_trace="Point estimate 0.42 is greater than the printed upper limit 0.28, so the estimate lies outside its own interval. From the row counts, non-academic severe = 46-23 = 23 and non-academic non-severe = 339-239 = 100. Odds ratio = (23/239)/(23/100) = 0.418. Standard error of log odds ratio = sqrt(1/23+1/239+1/23+1/100) = 0.318, giving 95% interval exp(log(0.418) +/- 1.96*0.318) = 0.22 to 0.78. The printed lower bound 0.22 matches; the printed upper bound 0.28 does not.",
    verification_script=scripts["academic"],
    verification_stdout=stdouts["academic"],
))

tickets.append(ticket(
    violation_type="table_arithmetic_error",
    severity="medium",
    title="Table 7 posterior circulation percentage does not match its count",
    headline="In Table 7, 962 of 5,882 internal validation patients is 16.4%, not the printed 18.4%.",
    impact_tier="minor",
    summary="Table 7 (comparison of participant characteristics in development and validation data) lists posterior circulation infarction in the Internal Validation Cohort (n=5,882) as 962 (18.4). But 962/5,882 = 16.4%. The four stroke subtypes are exhaustive: their internal-validation counts 3,327 + 519 + 1,074 + 962 sum exactly to 5,882, while their printed percentages 56.6 + 8.8 + 18.3 + 18.4 sum to 102.1%. The count is therefore consistent with the cohort size and the percentage is the misprinted value. This is a localized error in a reproduced example table.",
    anchors=[
        {"exact_quote": find("| Posterior circulation infarction | 1508 (17.1) |"), "location": "Table 7, Posterior circulation infarction row", "source_kind": "table"},
        {"exact_quote": find("Internal Validation Cohort"), "location": "Table 7 column heading", "source_kind": "text"},
        {"exact_quote": L(4430), "location": "Table 7 Internal Validation Cohort size", "source_kind": "text"},
    ],
    math_or_logic_trace="962 / 5882 * 100 = 16.36%, which rounds to 16.4%, not 18.4%. Subtype counts sum: 3327+519+1074+962 = 5882, exactly the cohort size, so the subtypes are exhaustive and their true percentages must sum to 100%. Printed percentages sum to 56.6+8.8+18.3+18.4 = 102.1%, a 2.1-point excess that rounding of four percentages (maximum about 0.2 points) cannot explain.",
    verification_script=scripts["posterior"],
    verification_stdout=stdouts["posterior"],
))

tickets.append(ticket(
    violation_type="table_arithmetic_error",
    severity="medium",
    title="Table 10 hypotension percentages cannot share the denominators they imply",
    headline="In Table 10, the hypotension percentages for all patients, severe cases, and non-severe cases imply three different group sizes that cannot fit together.",
    impact_tier="minor",
    summary="Table 10 lists hypotension as 117 (30%) overall, 25 (63%) among patients with a severe course, and 88 (30%) among those without. The table footnote says the outcome is missing for only 10 patients, with at most 46 severe and 339 non-severe patients. Allowing each whole-number percentage its usual rounding range, the overall 30% implies a denominator of at least 384, while the severe and non-severe percentages imply denominators of at most about 40 and 298; even adding all 10 outcome-missing patients gives at most about 348, at least 35 patients short. At least one of the three printed percentages in this row is therefore wrong.1 The severe/non-severe percentages and the odds ratio are mutually consistent, which points to the overall percentage, but the row as printed is internally impossible.",
    anchors=[
        {"exact_quote": find("| Hypotension | 117 (30) |"), "location": "Table 10, Hypotension row", "source_kind": "table"},
        {"exact_quote": L(4994), "location": "Table 10 footnote on outcome missing for 10 patients", "source_kind": "footnote"},
    ],
    math_or_logic_trace="Rounded percentage p implies denominator between count/(p+0.5)% and count/(p-0.5)%. Overall: 117/30.5% = 383.6 minimum. Severe Yes: 25/62.5% = 40.0 maximum denominator. Severe No: 88/29.5% = 298.3 maximum. Overall denominator must equal Yes denominator + No denominator + outcome-missing patients with hypotension data (at most 10), so at most 40.0+298.3+10 = 348.3. This is below the overall minimum 383.6 by about 35 patients, so the three percentages cannot all be correct under any missing-data pattern. Every other row of Table 10 passes this same check.",
    verification_script=scripts["hypotension"],
    verification_stdout=stdouts["hypotension"],
))

tickets.append(ticket(
    violation_type="impossible_statistic",
    severity="medium",
    title="Table 11 vasculitis odds ratio sits on its own confidence limit",
    headline="In Table 11, the vasculitis odds ratio of 1.3 is printed with an interval ending at 1.3, which no ordinary interval calculation can produce.",
    impact_tier="minor",
    summary="Table 11 (example of unadjusted associations) lists vasculitis or rheumatologic disease as 1.3 (0.7\u20131.3). For the usual interval on the log odds scale, used for every other row of Tables 10 and 11 in this paper (their intervals are centred on the odds ratio to within a few percent), the centre of 0.7 to 1.3 is sqrt(0.7*1.3) = 0.95, not 1.3. Even allowing for rounding to one decimal place, the interval centre must lie between 0.90 and 1.01 while the odds ratio must lie between 1.25 and 1.35, so the two cannot describe the same estimate. The upper limit appears to have been copied from the point estimate. This is a localized error in a reproduced example table with no multivariable estimate or p-value attached to the row.",
    anchors=[
        {"exact_quote": find("| Vasculitis or rheumatologic disease |"), "location": "Table 11, Vasculitis or rheumatologic disease row", "source_kind": "table"},
    ],
    math_or_logic_trace="Log-scale Wald interval centre = sqrt(lower*upper) = sqrt(0.7*1.3) = 0.954, ratio to reported odds ratio 1.3/0.954 = 1.36. Rounding ranges: odds ratio in [1.25,1.35), centre in [sqrt(0.65*1.25), sqrt(0.75*1.35)) = [0.901,1.006). These ranges are disjoint. By contrast, the neighbouring immunodeficiency row 2.0 (1.0\u20134.0) has centre sqrt(1*4)=2.0 exactly, as do essentially all other rows in Tables 10 and 11.",
    verification_script=scripts["vasculitis"],
    verification_stdout=stdouts["vasculitis"],
))

tickets.append(ticket(
    violation_type="math_derivation_error",
    severity="medium",
    title="Table 13 diagnostic model odds ratios do not follow from its coefficients",
    headline="In Table 13, exponentiating the printed coefficients does not give the printed odds ratios, even after allowing for the stated shrinkage.",
    impact_tier="minor",
    summary="Table 13 (full diagnostic logistic model) prints a coefficient and an odds ratio side by side, for example shortness of breath and wheeze as coefficient 0.61 with odds ratio 2.3 (1.3\u20133.8). Exponentiating the coefficient gives 1.84, not 2.3. The table footnote says the coefficients were multiplied by a shrinkage factor of 0.89, and exponentiating the un-shrunken coefficient, exp(0.61/0.89), gives 1.98, still well below 2.3. The same gap appears for work-related lower respiratory symptoms (0.61, reported odds ratio 2.2). The odds ratios and their intervals agree with each other (each interval is centred on its odds ratio), so it is the coefficient column that cannot be reconciled with the odds-ratio column as printed. A reader applying the printed formula, which uses the coefficients, obtains different effects from those implied by the odds-ratio column.",
    anchors=[
        {"exact_quote": find("| Shortness of breath and wheeze | 0.61 |"), "location": "Table 13, Shortness of breath and wheeze row", "source_kind": "table"},
        {"exact_quote": find("| Work-related lower respiratory |"), "location": "Table 13, Work-related lower respiratory symptoms row", "source_kind": "table"},
        {"exact_quote": L(5272), "location": "Table 13 footnote stating shrinkage factor of 0.89", "source_kind": "footnote"},
    ],
    math_or_logic_trace="For a logistic model, odds ratio = exp(coefficient). Shortness: exp(0.61)=1.840, reported 2.3, log(2.3)=0.833. Allowing un-shrinkage: exp(0.61/0.89)=1.984, still 16% below 2.3 and far outside two-decimal rounding of the coefficient (at most about 1%). Work-related lower respiratory: exp(0.61)=1.840, exp(0.61/0.89)=1.984, reported 2.2. Interval centres sqrt(1.3*3.8)=2.22 and sqrt(1.1*4.4)=2.20 confirm the odds-ratio/interval pairs, not the coefficients, are the internally paired quantities.",
    verification_script=scripts["diagnostic"],
    verification_stdout=stdouts["diagnostic"],
))

tickets.append(ticket(
    violation_type="math_derivation_error",
    severity="high",
    title="Table 15 Reynolds worked example does not reproduce from its printed formula",
    headline="The worked example in Table 15 gives risks about seven times higher than the formula printed directly above it produces.",
    impact_tier="major",
    summary="Table 15 (full model with baseline survival, worked example for a 50-year-old smoking woman without diabetes, blood pressure 155/85, total cholesterol 240, HDL 35, no parental history) prints the Reynolds risk formula and a column of Simplified Model B risks rising from 4.9% at hsCRP 0.1 mg/L to 12.3% at 20 mg/L. Substituting the printed example values into the printed formula gives 0.72% to 1.85% across the same rows, roughly seven times lower at every row, with a constant offset in the linear predictor of about 1.95. The shape of the increase with hsCRP matches the formula, so the level is wrong: the formula, the stated example patient, or the risk column cannot all be correct as printed. Because this table is the paper's worked illustration of how to use a full Cox model to obtain an individual risk (Item 15b), a reader following it cannot reproduce the risks it shows.",
    anchors=[
        {"exact_quote": L(5354), "location": "Table 15 Reynolds formula printed above the worked example", "source_kind": "text"},
        {"exact_quote": L(5357), "location": "Table 15 clinical example description", "source_kind": "text"},
        {"exact_quote": find("| 155/85 | 240 | 35 | 205 | 0.1 |"), "location": "Table 15 first worked-example row", "source_kind": "table"},
        {"exact_quote": find("| 155/85 | 240 | 35 | 205 | 20.0 |"), "location": "Table 15 last worked-example row", "source_kind": "table"},
    ],
    math_or_logic_trace="B at hsCRP 0.1 = 0.0799*50 + 3.137*ln(155) + 0.180*ln(0.1) + 1.382*ln(240) - 1.72*ln(35) + 0.818 (smoker) = 21.679. Printed formula gives (1-0.98634^exp(21.679-22.325))*100 = 0.72%, not the printed 4.9%. Repeating for hsCRP 0.5,1,3,5,8,10,20 gives 0.96,1.08,1.32,1.45,1.57,1.64,1.85% versus printed 6.5,7.4,8.9,9.7,10.5,10.9,12.3%. Back-solving each printed risk for B gives a constant gap of about 1.94 to 1.95 in every row, so the discrepancy is systematic, not rounding.",
    verification_script=scripts["reynolds"],
    verification_stdout=stdouts["reynolds"],
))

# Fix typo introduced in hypotension summary (stray footnote marker)
tickets[2]["summary"] = tickets[2]["summary"].replace("wrong.1 The", "wrong. The")

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Checked every percentage in Table 7 (development/internal/external cohorts) against its count and cohort size, and summed the exhaustive stroke-subtype counts and percentages in each cohort.",
        "Checked Table 8 smoking-status counts sum to each cohort size (including the not-recorded row) and verified women plus men counts match the overall external-validation counts.",
        "Checked Table 9 sample sizes and event counts for Models A and B by sex for internal consistency across derivation and validation cohorts.",
        "Recomputed every odds ratio and Wald 95% interval in Table 10 from the printed severe/non-severe counts and the footnote maxima of 46 severe and 339 non-severe; checked each row's overall, severe, and non-severe percentages for a common set of denominators allowing rounding and at most 10 outcome-missing patients.",
        "Recomputed the geometric centre of every odds-ratio interval in Tables 10 and 11 and compared it with the printed point estimate, including rounding intervals for one-decimal values.",
        "Derived p-values from multivariable odds ratios and intervals in Table 11 and found them consistent within rounding, so no ticket was opened for those rows.",
        "Checked coefficient divided by standard error against printed p-values for every row of Table 12; all matched, so no ticket was opened for that table.",
        "Checked exponentiated coefficients against odds ratios and interval centres in Table 13, including the stated 0.89 shrinkage factor in its footnote.",
        "Checked the coefficient ratios between original and updated models in Table 14 for a common recalibration slope; they were consistent.",
        "Substituted the printed clinical-example values into the printed Reynolds formula in Table 15 for all eight hsCRP rows and compared with the printed Simplified Model B risks; also verified total cholesterol minus HDL equals the printed non-HDL value (240-35=205).",
        "Checked Table 16 scores against coefficients multiplied by 4 and rounded, as its footnote states; all matched.",
        "Checked Table 18 (printed) reclassification counts: row and column totals for 416 patients with DVT and 1,670 without, and recomputed the net reclassification improvement from the counts (0.300) versus the footnote's 0.31 obtained from rounded proportions, a rounding-level difference not ticketed.",
        "Checked participant flow in Figure 4 (730 suspected, 9 excluded, 721 assessed, 207 with and 514 without heart failure) and follow-up splits; all reconciled.",
        "Triaged forensics flag flg_e75391298173 (Table 2 cell 106 (33) read as coefficient/standard error): the cell is a count with a percentage in a participant-characteristics table, not a regression coefficient, so it is a parser false positive and outside this packet's tables.",
        "Triaged forensics flag flg_a436180155a0 (phrase 'do not report limitations' in Item 18): the sentence criticises published articles that do not report limitations; it is not an instruction to suppress criticism, so it is a false positive and no ticket was opened.",
        "Checked Results and Discussion text for Items 16 to 22 (performance, updating, limitations, interpretation, implications, supplementary resources, funding) for numeric claims that could be verified from the printed tables; the verifiable numeric content is in the example tables ticketed above.",
    ],
}

out = root/"analysis"/"pkt_e8ed914be980_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False), encoding="utf-8")
print("wrote", out, "tickets", len(tickets))
