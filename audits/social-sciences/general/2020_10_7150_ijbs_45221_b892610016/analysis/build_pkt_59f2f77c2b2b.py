import json, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_7d40130319a3/data/papers/10_7150_ijbs_45221_b892610016")
OUT = ROOT / "analysis" / "pkt_59f2f77c2b2b_submission.json"

S1 = '''# Paper Table 2: marital status counts are Married 3836, Never-married 2744, Others 330.
# Paper Table 2 reports Others as 330 (33.0). Final analysed sample size is 6910 (Results).
total = 6910
others_n = 330
reported_pct = 33.0
marital_counts = [3836, 2744, 330]
reported_pcts = [55.5, 39.7, 33.0]
calc_pct = others_n / total * 100
print(f"330 / 6910 * 100 = {calc_pct:.4f}% (reported: {reported_pct:.1f}%)")
print(f"Sum of reported marital percentages = {sum(reported_pcts):.1f}% (a partition must sum to 100%)")
print(f"Sum of marital counts = {sum(marital_counts)} (matches final sample: {sum(marital_counts) == total})")
'''

S2 = '''# Paper Table 5: Marital status (others vs married), OR 2.00 (95% CI 1.01 to 3.96), P=0.046.
# Results text gives the same OR with P<0.001.
# Wald check: SE(log OR) from the CI, z = log(OR)/SE, two-sided normal P.
import math
from scipy import stats
or_est, lo, hi = 2.00, 1.01, 3.96
se = (math.log(hi) - math.log(lo)) / (2 * 1.959964)
z = math.log(or_est) / se
p = 2 * stats.norm.sf(abs(z))
print(f"SE(log OR) = {se:.4f}")
print(f"z = {z:.3f}")
print(f"Wald P from OR and CI = {p:.5f} (Paper Table 5 reports 0.046; Results text reports <0.001)")
# Rounding-feasible range: OR and CI limits are given to 2 dp, so each true value is within 0.005.
ln_min = math.log(or_est - 0.005)
ln_max = math.log(or_est + 0.005)
se_min = (math.log(hi - 0.005) - math.log(lo + 0.005)) / (2 * 1.959964)
se_max = (math.log(hi + 0.005) - math.log(lo - 0.005)) / (2 * 1.959964)
p_min = 2 * stats.norm.sf(ln_max / se_min)
p_max = 2 * stats.norm.sf(ln_min / se_max)
print(f"P range allowing for 2-dp rounding of OR/CI = [{p_min:.5f}, {p_max:.5f}] (still far from <0.001)")
'''

S3 = '''# Results text, crowded places: male vs female OR 1.37, P=0.019.
# Results text, not wearing a mask: male vs female OR 1.37, P=0.019 (identical values).
# Paper Table 7, not wearing a mask: male vs female OR 1.89 (95% CI 1.32 to 2.63), P=0.001.
text_crowded = (1.37, 0.019)
text_mask = (1.37, 0.019)
table_mask = (1.89, 0.001)
print(f"Text crowded-place result: OR {text_crowded[0]:.2f}, P {text_crowded[1]:.3f}")
print(f"Text not-wearing-mask result: OR {text_mask[0]:.2f}, P {text_mask[1]:.3f}")
print(f"Table 7 not-wearing-mask result: OR {table_mask[0]:.2f}, P {table_mask[1]:.3f}")
print(f"Text values identical for both outcomes: {text_crowded == text_mask}")
print(f"Table OR / text OR = {table_mask[0]/text_mask[0]:.4f} (difference = {table_mask[0]-text_mask[0]:.2f})")
'''

S4 = '''# Borderline reported P values in the paper regression tables:
# Table 3 unemployment vs mental labor (knowledge) 0.040;
# Table 5 marital others (disagree) 0.046, students (do not know) 0.043, age 30-49 (do not know) 0.048;
# Table 7 male (crowded place) 0.019, students (crowded place) 0.007.
# At least 30 omnibus tests were run before modelling: 6 demographic variables for knowledge
# in Table 2, plus 6 variables x 2 attitude outcomes in Table 4, plus 6 x 2 practice outcomes in Table 6.
# The paper states a single two-sided significance level of P<0.05 with no multiplicity adjustment,
# and logistic-regression factors were selected by a backward stepwise method.
import math
from scipy import stats
borderline = [
    ("Unemployed vs mental labor, knowledge (Table 3)", 0.040),
    ("Marital others vs married, disagree (Table 5)", 0.046),
    ("Students vs mental labor, do not know (Table 5)", 0.043),
    ("Age 30-49 vs 50+, do not know (Table 5)", 0.048),
    ("Male vs female, crowded place (Table 7)", 0.019),
    ("Students vs mental labor, crowded place (Table 7)", 0.007),
]
m = 6 + 6 * 2 + 6 * 2
alpha = 0.05 / m
print(f"Minimum omnibus-test count m = 6 + 12 + 12 = {m}")
print(f"Bonferroni alpha for m=30 at family-wise 0.05 = {alpha:.6f}")
for label, p in borderline:
    print(f"{label}: reported P={p:.3f}, Bonferroni-adjusted P={min(1.0, m * p):.3f}")
# For contrast, Wald P values implied by the reported CIs for the knowledge-score odds ratios:
knowledge = [
    ("Disagree, per point (Table 5): OR 0.82 (0.77, 0.88)", 0.82, 0.77, 0.88),
    ("Do not know, per point (Table 5): OR 0.81 (0.77, 0.85)", 0.81, 0.77, 0.85),
    ("No confidence, per point (Table 5): OR 0.75 (0.70, 0.80)", 0.75, 0.70, 0.80),
    ("Crowded place, per point (Table 7): OR 0.90 (0.85, 0.96)", 0.90, 0.85, 0.96),
    ("Not wearing mask, per point (Table 7): OR 0.78 (0.73, 0.83)", 0.78, 0.73, 0.83),
]
for label, or_est, lo, hi in knowledge:
    se = (math.log(hi) - math.log(lo)) / (2 * 1.959964)
    p = 2 * stats.norm.sf(abs(math.log(or_est) / se))
    print(f"{label}: Wald P={p:.3g} (below Bonferroni alpha: {p < alpha})")
'''

S6 = '''# (a) Paper Table 3: middle school vs masters degree and above, coefficient -1.346, SE 0.060, t=22.030.
# (b) Paper Table 7: male vs female for not wearing a mask, OR 1.89 (95% CI 1.32 to 2.63), P=0.001.
import math
from scipy import stats
coef, se, t_rep = 1.346, 0.060, 22.030
print(f"(a) |coef|/SE = {coef/se:.4f} (reported t = {t_rep:.3f})")
t_min = (coef - 0.0005) / (se + 0.0005)
t_max = (coef + 0.0005) / (se - 0.0005)
print(f"    t range allowing for 3-dp rounding = [{t_min:.3f}, {t_max:.3f}] (reported 22.030 is outside)")
print(f"    SE implied by coef/t = {coef/t_rep:.4f} (reported SE 0.060)")
or_est, lo, hi, p_rep = 1.89, 1.32, 2.63, 0.001
se_log = (math.log(hi) - math.log(lo)) / (2 * 1.959964)
p_point = 2 * stats.norm.sf(abs(math.log(or_est) / se_log))
ln_min, ln_max = math.log(or_est - 0.005), math.log(or_est + 0.005)
se_min = (math.log(hi - 0.005) - math.log(lo + 0.005)) / (2 * 1.959964)
se_max = (math.log(hi + 0.005) - math.log(lo - 0.005)) / (2 * 1.959964)
p_min = 2 * stats.norm.sf(ln_max / se_min)
p_max = 2 * stats.norm.sf(ln_min / se_max)
print(f"(b) Wald P from OR/CI = {p_point:.6f} (reported P = {p_rep:.3f})")
print(f"    P range allowing for 2-dp rounding = [{p_min:.6f}, {p_max:.6f}] (reported 0.001 rounds from [0.0005, 0.0015), disjoint)")
'''

def run_script(code):
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "verify.py"
        p.write_text(code, encoding="utf-8")
        r = subprocess.run([sys.executable, str(p)], cwd=td, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f"script failed:\n{r.stderr}\n{code}")
    return r.stdout.strip()

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind}

tickets = []

tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Table 2 marital-status percentage for 'Others' is arithmetically impossible",
    "summary": "In Table 2, the 'Others' marital-status group is listed as 330 (33.0). With the final analysed sample of 6,910, 330 people are 4.8% of the sample, not 33.0%. The three reported marital-status percentages (55.5%, 39.7% and 33.0%) sum to 128.2%, although marital status partitions the sample into mutually exclusive groups whose shares must sum to 100%. The underlying counts are correct (3,836 + 2,744 + 330 = 6,910) and the group size of 330 is used consistently in the later tables, so this is a wrong percentage rather than a wrong group size, and it does not change the findings.",
    "headline": "One marital-status share adds up to more than the whole sample",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "neutral",
    "anchors": [
        anchor("Others* | 330(33.0)", "Paper Table 2, Marital status row, Others group", "table"),
        anchor("3836(55.5)", "Paper Table 2, Marital status row, Married group", "table"),
        anchor("2744(39.7)", "Paper Table 2, Marital status row, Never-married group", "table"),
        anchor("virus, the final sample consisted of 6910 participants.", "Results text, sample flow paragraph", "text"),
    ],
    "math_or_logic_trace": "Final sample n = 6,910. Others count = 330. 330/6,910 x 100 = 4.7757%, which rounds to 4.8%, not the reported 33.0%. Reported marital percentages: 55.5 + 39.7 + 33.0 = 128.2%, impossible for a partition. Counts: 3,836 + 2,744 + 330 = 6,910, so the count (not the percentage) is the internally consistent number.",
    "verification_script": S1,
    "verification_stdout": run_script(S1),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "statcheck_decision_error",
    "severity": "high",
    "title": "Results text overstates the marital-status association as P<0.001 (Table 5: P=0.046)",
    "summary": "The Results text states that marital status 'others' (versus married) was associated with disagreeing that COVID-19 would finally be controlled, giving an odds ratio of 2.00 with P<0.001. Table 5 gives the same odds ratio, 2.00, with a 95% confidence interval of 1.01 to 3.96 and P=0.046: a result that only just clears the 0.05 threshold, not an overwhelming one. Recomputing the P value from the reported odds ratio and confidence interval gives about 0.047, matching the table. The knowledge-score result in the same sentence (odds ratio 0.82) genuinely is P<0.001, which may explain the copy error. The marital-status finding remains nominally significant and the main knowledge conclusion is unaffected, but the strength of this secondary demographic claim is overstated in the text by orders of magnitude.",
    "headline": "A borderline result is described as if it were overwhelming evidence",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("marital status of “others” (vs. married, OR: 2.00,", "Results text, attitudes paragraph, disagreement sentence", "text"),
        anchor("P<0.001) and COVID-19 knowledge score (OR: 0.82,", "Results text, attitudes paragraph, disagreement sentence (P value attached to marital status)", "text"),
        anchor("| Marital status (others* vs. married) | 2.00 (1.01, 3.96) | 0.046 |", "Paper Table 5, A1 disagree panel, Marital status row", "table"),
    ],
    "math_or_logic_trace": "Table 5: OR 2.00, 95% CI 1.01 to 3.96, P=0.046. SE(log OR) = (ln 3.96 - ln 1.01)/(2 x 1.959964) = 0.3486. z = ln(2.00)/0.3486 = 1.989. Two-sided Wald P = 0.04674, matching Table 5. Allowing every reported number to be rounded to 2 decimal places still confines P to [0.04497, 0.04855]. No rounding explanation can produce P<0.001. The P<0.001 in the text attaches to the marital-status odds ratio, while the knowledge-score odds ratio (0.82) in the same sentence is the one that is genuinely below 0.001.",
    "verification_script": S2,
    "verification_stdout": run_script(S2),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "high",
    "title": "Results text repeats the crowded-place male effect for not wearing a mask (Table 7 differs)",
    "summary": "The Results text gives the male-versus-female odds ratio as 1.37 with P=0.019 twice in consecutive sentences: first, correctly, for going to a crowded place, and then again verbatim for not wearing a mask when leaving home. Table 7 reports the not-wearing-a-mask result as an odds ratio of 1.89 (95% confidence interval 1.32 to 2.63) with P=0.001. The direction and nominal significance are the same, so the qualitative finding stands, but anyone quoting the text will cite the wrong effect size: the text understates the reported odds ratio by 0.52, and the table value is about 38% higher than the text value. The knowledge-score result for mask wearing in the same sentence (odds ratio 0.78) does match Table 7.",
    "headline": "The text understates how much more likely men were to skip a mask",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
        anchor("(vs. female, OR: 1.37, P=0.019), occupation of", "Results text, practices paragraph, crowded-place sentence", "text"),
        anchor("Male gender (vs. female, OR: 1.37, P=0.019),", "Results text, practices paragraph, not-wearing-a-mask sentence", "text"),
        anchor("not wearing a mask outside (Table 7).", "Results text, practices paragraph, end of not-wearing-a-mask sentence", "text"),
        anchor("1.89 (1.32, 2.63)", "Paper Table 7, P2 not wearing a mask panel, Gender row", "table"),
    ],
    "math_or_logic_trace": "Text, crowded place: male vs female OR 1.37, P=0.019 (matches Table 7 crowded-place panel). Text, not wearing a mask: male vs female OR 1.37, P=0.019 (identical pair). Table 7, not wearing a mask: OR 1.89 (1.32, 2.63), P=0.001. 1.89/1.37 = 1.3796, difference 0.52. The identical text pair therefore cannot be the correct report of both outcomes; the mask sentence appears to repeat the crowded-place values.",
    "verification_script": S3,
    "verification_stdout": run_script(S3),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "multiple_comparisons",
    "severity": "high",
    "title": "Backward-stepwise selection with unadjusted repeated testing leaves borderline secondary findings fragile",
    "summary": "Attitude and practice models were built by backward stepwise selection (only retained, significant factors are shown in Tables 5 and 7), on top of at least 30 unadjusted omnibus tests: six demographic variables for knowledge in Table 2, six variables by two attitude outcomes in Table 4, and six by two practice outcomes in Table 6. The paper states a single two-sided 0.05 significance level with no allowance for repeated testing, and the stepwise removal criterion is not stated beyond that general level. Several reported secondary findings sit just below 0.05: unemployment and knowledge (P=0.040), marital status 'others' and disagreement (P=0.046), students and 'don't know' (P=0.043), age 30-49 and 'don't know' (P=0.048), and male sex and crowded places (P=0.019). Even a simple Bonferroni allowance for just the 30 omnibus tests (alpha = 0.0017) would not retain any of these, and the actual number of candidate coefficients searched by the stepwise procedure was larger. Post-selection P values from stepwise searches are also known to be too optimistic for the retained variables. By contrast, the headline knowledge-score odds ratios (0.75 to 0.90) imply Wald P values well below 0.0017, so the main knowledge associations survive this concern; the fragile part is the set of borderline demographic claims built around them.",
    "headline": "Many borderline findings may be chance results from repeated testing",
    "impact_tier": "major",
    "claim_ids": ["C2", "C4", "C5"],
    "direction": "weakens",
    "anchors": [
        anchor("Factors were selected with a\nbackward\nstepwise\nmethod.", "Statistical analysis section, description of logistic-regression factor selection", "text"),
        anchor("The statistical significance level was set at p < 0.05", "Statistical analysis section, significance level sentence", "text"),
        anchor("| Occupation (unemployment vs. mental labor) | -0.158 | 0.077 | 2.055 | 0.040 |", "Paper Table 3, unemployment row", "table"),
        anchor("| Occupation (students vs. mental labor) | 0.73 (0.53, 0.99) | 0.043 |", "Paper Table 5, A1 unknown panel, students row", "table"),
        anchor("| Age-group (30-49 vs. 50+ years) | 1.54 (1.01, 2.37) | 0.048 |", "Paper Table 5, A1 unknown panel, age 30-49 row", "table"),
    ],
    "math_or_logic_trace": "Omnibus test count before modelling: Table 2 tests knowledge by 6 demographic variables = 6 tests; Table 4 tests 2 attitude outcomes by 6 variables = 12; Table 6 tests 2 practice outcomes by 6 variables = 12; minimum total m = 30, before counting any regression coefficients screened by backward stepwise selection. Bonferroni alpha = 0.05/30 = 0.001667. Borderline reported P values 0.040, 0.046, 0.043, 0.048, 0.019 and 0.007 all exceed 0.001667, and their Bonferroni-adjusted P values (30 x P, capped at 1) are 1.000, 1.000, 1.000, 1.000, 0.570 and 0.210. Wald P values implied by the reported confidence intervals for the five knowledge-score odds ratios are about 5.7e-09, 6.5e-17, 3.0e-17, 6.9e-04 and 3.3e-14, all below 0.001667, so the central knowledge associations are not the fragile element.",
    "verification_script": S4,
    "verification_stdout": run_script(S4),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "One-time survey associations are presented as a basis for health-education effectiveness",
    "summary": "Knowledge, attitudes and practices were each measured once, at the same time, in an online convenience survey run from 27 January to 1 February 2020, with no intervention, no follow-up and no randomisation. The abstract nevertheless concludes that health education programmes aimed at improving COVID-19 knowledge 'are helpful for' residents to hold optimistic attitudes and maintain appropriate practices, and the discussion and summary likewise present raising knowledge as a route to improving attitudes and practices. A one-time correlation cannot distinguish knowledge causing cautious behaviour from cautious, health-conscious people seeking out knowledge, and it cannot rule out confounding by education and other demographics; indeed, in the paper's own adjusted models higher education predicts higher knowledge yet also predicts more 'don't know' answers and less confidence. The descriptive and associational results can stand, but the programme-effectiveness implication does not follow from this design.",
    "headline": "A one-time survey cannot prove that teaching facts changes attitudes or behavior",
    "impact_tier": "major",
    "claim_ids": ["C3", "C5"],
    "direction": "weakens",
    "anchors": [
        anchor("Health education programs aimed at improving COVID-19 knowledge are helpful for", "Abstract, concluding sentences", "text"),
        anchor("Chinese residents to hold optimistic attitudes and maintain appropriate practices.", "Abstract, concluding sentences (completion of the health-education claim)", "text"),
        anchor("This cross-sectional survey was conducted from", "Participants section, opening sentence", "text"),
        anchor("which may also result in improvements in their", "Discussion, paragraph on knowledge and attitudes/practices (health-education interpretation)", "text"),
    ],
    "math_or_logic_trace": "Design logic: a single cross-sectional measurement of knowledge (X), attitudes and practices (Y) identifies only their contemporaneous association. At least three causal structures generate the same association: (1) X causes Y (the paper's implied programme logic), (2) Y causes X (people already taking precautions seek information), and (3) a common cause such as education causes both (the paper's Table 5 shows education predicts knowledge and, after adjustment, also predicts 'don't know' answers and no confidence, in the opposite direction to the simple programme story). With no intervention, temporal ordering or exogenous variation in knowledge, structures (1)-(3) cannot be separated, so claims that health-education programmes 'are helpful for' attitudes and practices exceed what the design can support. The associational odds ratios themselves are not challenged by this point.",
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Two reported test values are inconsistent with their companion statistics beyond rounding",
    "summary": "Two regression rows do not add up internally, even after allowing for rounding of the printed numbers. In Table 3, the middle-school row reports a coefficient of -1.346, a standard error of 0.060 and t = 22.030, but 1.346/0.060 = 22.43, and no values that round to the printed coefficient and standard error can give a t below about 22.24; the standard error implied by the coefficient and t is 0.0611, not 0.060. In Table 7, the male row for not wearing a mask reports an odds ratio of 1.89 with a 95% confidence interval of 1.32 to 2.63 and P=0.001, but the odds ratio and interval imply a Wald P value of about 0.0003, and every value consistent with rounding the printed numbers gives P below 0.0004, which would round to 0.000, not 0.001. Both results remain highly significant either way, so the findings are unchanged; at least one number in each row is misreported.",
    "headline": "Two test results do not match the numbers printed next to them",
    "impact_tier": "minor",
    "claim_ids": ["C2", "C5"],
    "direction": "neutral",
    "anchors": [
        anchor("| Education (middle school and below vs. master’s degree and above) | -1.346 | 0.060 | 22.030 | <0.001 |", "Paper Table 3, middle school and below row", "table"),
        anchor("1.89 (1.32, 2.63)", "Paper Table 7, P2 not wearing a mask panel, Gender row (odds ratio and confidence interval)", "table"),
    ],
    "math_or_logic_trace": "(a) |coef|/SE = 1.346/0.060 = 22.4333, not 22.030. Rounding-feasible t range: coefficient in [1.3455, 1.3465], SE in [0.0595, 0.0605], so t must lie in [22.240, 22.630]; reported 22.030 is outside. SE implied by coef/t = 1.346/22.030 = 0.0611, which rounds to 0.061, not the printed 0.060. (b) SE(log OR) = (ln 2.63 - ln 1.32)/(2 x 1.959964) = 0.1759; z = ln(1.89)/0.1759 = 3.62; Wald P = 0.000295. Rounding-feasible P range for OR/CI printed to 2 dp is [0.000247, 0.000350]; a reported P of 0.001 must come from [0.0005, 0.0015), which is disjoint from the feasible range. All other Table 3 t values and all other exactly reported Table 5/Table 7 P values do overlap their rounding-feasible ranges.",
    "verification_script": S6,
    "verification_stdout": run_script(S6),
    "related_flag_ids": [],
})

checks = [
    "Recomputed every percentage in Paper Table 2 from its count and the final sample of 6,910, and summed each demographic partition (found the marital-status 'Others' percentage error; all other percentages correct).",
    "Recomputed all row sums and percentages in Paper Tables 4 and 6 from the subgroup denominators in Table 2, and checked that the outcome totals are identical across every stratification (agree 6,271; disagree 133; don't know 506; confident 6,713; not confident 197; crowded place 252 yes; mask 6,772 yes and 138 no): all counts and percentages are internally consistent, confirming that the 117 automated flags merely misread 'n (%)' cells as regression coefficient/standard-error pairs and are false positives.",
    "Recomputed chi-square omnibus tests for Paper Tables 4 and 6 from the printed counts and compared them with the Results text and significance stars (text statements about which groupings differ, including the residence exception for crowded places, are consistent; no material star errors beyond rounding-level ambiguity).",
    "Recomputed every t value in Paper Table 3 as coefficient divided by standard error, with rounding-feasible intervals (only the middle-school row falls outside its feasible range).",
    "Recomputed Wald P values from every odds ratio and 95% confidence interval in Paper Tables 5 and 7, with rounding-feasible intervals (all exactly reported P values are consistent with rounding except the Table 7 male/mask row; the marital-status text P<0.001 is inconsistent).",
    "Compared every odds ratio and P value quoted in the abstract and Results text against Paper Tables 5 and 7 (found the duplicated male effect for mask wearing and the marital-status P value error; other quoted values match).",
    "Checked the knowledge-score arithmetic: the 12 item correct rates in Paper Table 1 average 89.74% (sum 1,076.9/12), consistent with the reported mean of 10.8 out of 12 and '90% correct', and education-group means reproduce the overall mean and standard deviation within rounding.",
    "Recomputed the Table 2 t/F statistics approximately from the rounded group means and standard deviations; the differences from the printed values are within what rounding of the inputs to one decimal place can explain, so no flaw was opened for those.",
    "Checked the sample flow (6,919 completers minus 9 excluded = 6,910 analysed) and that every demographic grouping sums to 6,910; also verified the Discussion statement that 82.4% held an associate degree or above ((1,306+3,043+1,344)/6,910).",
    "Assessed the analysis plan against the reported models: backward-stepwise logistic selection with a single unadjusted 0.05 level over at least 30 omnibus tests, and the causal health-education wording in the abstract and discussion against the one-time cross-sectional design (both reported as tickets).",
    "Checked for GRIM-type impossibilities in the reported knowledge-score means (integer 0-12 scores with the given group sizes): all printed means to one decimal place are attainable, so no ticket was opened.",
]

submission = {
    "new_tickets": tickets,
    "checks_performed": checks,
}

# sanity: every anchor quote (whitespace collapsed) must occur in paper.md
paper = (ROOT / "parsed" / "paper.md").read_text(encoding="utf-8")
def norm(s):
    for a, b in [("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'")]:
        s = s.replace(a, b)
    return " ".join(s.split())
paper_n = norm(paper)
for t in tickets:
    for a in t["anchors"]:
        if norm(a["exact_quote"]) not in paper_n:
            print("ANCHOR NOT IN PAPER.MD:", t["title"][:40], repr(a["exact_quote"][:80]))

OUT.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", OUT)
for t in tickets:
    print("---", t["title"])
    if "verification_stdout" in t:
        print(t["verification_stdout"])
