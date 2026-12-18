import json, subprocess, sys, pathlib

SCRIPT = r'''import math
# Standalone extension of the Table 2 mean check to Tables 3 and 4.
# All numbers below are hardcoded from Table 1 (means, SDs, correlations)
# and Tables 3-4 (printed coefficients) of the paper.
# For a balanced-panel intercept model the fitted value at the sample
# means must equal the ROA mean 0.069. With an interaction term the
# relevant regressor mean is E[X*Z] = mean(X)*mean(Z) + cov(X,Z),
# where cov comes from the Table 1 correlation and SDs.
# Intervals allow full rounding of every printed number in the
# direction most favourable to the printed table. A centred-product
# variant (product of demeaned focal and moderator variables, mains
# uncentred) is also computed; the paper states no centring.
means = {"ESG": 59.624, "E": 53.688, "S": 61.158, "G": 66.189, "Lev": 3.937,
         "LogSales": 3.449, "GDP": 3.017, "C1": 0.471, "C2": 0.173, "C3": 0.115,
         "C4": 0.202, "S21": 0.096, "S22": 0.115, "S23": 0.058, "S31": 0.221,
         "S44": 0.212, "S48": 0.048, "Slack": 1.750, "GID": 0.883}
sds = {"ESG": 10.323, "E": 14.047, "S": 10.688, "G": 13.177, "Slack": 1.826, "GID": 0.479}
corr = {("ESG", "Slack"): -0.130, ("E", "Slack"): -0.043, ("S", "Slack"): -0.184,
        ("G", "Slack"): -0.116, ("ESG", "GID"): 0.103, ("E", "GID"): 0.103,
        ("S", "GID"): 0.050, ("G", "GID"): 0.117}
def cov(a, b):
    return corr[(a, b)] * sds[a] * sds[b]
def cov_half(a, b):
    return 0.0005 * sds[a] * sds[b] + abs(corr[(a, b)]) * 0.0005 * (sds[a] + sds[b])
def eprod(a, b):
    return means[a] * means[b] + cov(a, b)
def eprod_half(a, b):
    return cov_half(a, b) + 0.0005 * abs(means[a]) + 0.0005 * abs(means[b])
# (label, const, non-interaction coefficients, interaction coef,
#  interaction halfwidth, focal var, moderator var, special halfwidths)
models = [
    ("Table3_V", -0.178, {"S21": 0.011, "S22": -0.023, "S23": -0.061, "S31": -0.085, "S44": -0.028, "S48": -0.023, "C1": -0.115, "C2": -0.014, "C3": -0.035, "C4": -0.059, "LogSales": 0.041, "Lev": -0.009, "GDP": 0.122, "Slack": -0.011, "ESG": -0.001}, 0.001, 0.0005, "ESG", "Slack", {}),
    ("Table3_VI", -0.161, {"S21": 0.073, "S22": 0.017, "S23": -0.001, "S31": -0.004, "S44": 0.028, "S48": 0.008, "C1": -0.071, "C2": -0.001, "C3": -0.012, "C4": -0.027, "LogSales": 0.039, "Lev": -0.009, "GDP": 0.124, "Slack": -0.010, "E": -0.001}, 0.0005, 0.00005, "E", "Slack", {"E": 0.00005}),
    ("Table3_VII", -0.189, {"S21": -0.004, "S22": -0.026, "S23": -0.066, "S31": -0.094, "S44": -0.037, "S48": -0.034, "C1": -0.128, "C2": -0.020, "C3": -0.044, "C4": -0.073, "LogSales": 0.041, "Lev": -0.009, "GDP": 0.124, "Slack": -0.007, "S": -0.001}, 0.0001, 0.00005, "S", "Slack", {}),
    ("Table3_VIII", -0.239, {"S21": 0.018, "S22": -0.026, "S23": -0.065, "S31": -0.077, "S44": -0.027, "S48": -0.030, "C1": -0.143, "C2": -0.020, "C3": -0.047, "C4": -0.077, "LogSales": 0.032, "Lev": -0.009, "GDP": 0.139, "Slack": 0.014, "G": -0.0006}, 0.0005, 0.00005, "G", "Slack", {"G": 0.00005}),
    ("Table4_9", -0.212, {"S21": -0.004, "S22": -0.029, "S23": -0.029, "S31": -0.081, "S44": -0.021, "S48": -0.016, "C1": -0.129, "C2": -0.021, "C3": -0.039, "C4": -0.072, "LogSales": 0.043, "Lev": -0.009, "GDP": 0.124, "GID": 0.015, "ESG": -0.001}, 0.001, 0.0005, "ESG", "GID", {}),
    ("Table4_10", -0.254, {"S21": 0.0, "S22": -0.030, "S23": -0.030, "S31": -0.070, "S44": -0.018, "S48": -0.015, "C1": -0.134, "C2": -0.025, "C3": -0.045, "C4": -0.076, "LogSales": 0.045, "Lev": -0.009, "GDP": 0.123, "GID": 0.021, "E": -0.0007}, 0.001, 0.0005, "E", "GID", {"E": 0.00005}),
    ("Table4_11", -0.208, {"S21": -0.008, "S22": -0.026, "S23": -0.045, "S31": -0.080, "S44": -0.026, "S48": -0.019, "C1": -0.139, "C2": -0.027, "C3": -0.047, "C4": -0.082, "LogSales": 0.046, "Lev": -0.009, "GDP": 0.120, "GID": -0.022, "S": -0.001}, -0.0001, 0.00005, "S", "GID", {}),
    ("Table4_12", -0.288, {"S21": -0.006, "S22": -0.037, "S23": -0.027, "S31": -0.077, "S44": -0.024, "S48": -0.021, "C1": -0.168, "C2": -0.031, "C3": -0.057, "C4": -0.101, "LogSales": 0.040, "Lev": -0.009, "GDP": 0.144, "GID": 0.019, "G": -0.0004}, 0.001, 0.0005, "G", "GID", {"G": 0.00005}),
]
for label, const, coefs, inter, inter_hw, f, m, special in models:
    base = const + sum(c * means[k] for k, c in coefs.items())
    half0 = 0.0005 + sum(special.get(k, 0.0005) * abs(means[k]) + abs(c) * 0.0005 for k, c in coefs.items())
    ep = eprod(f, m)
    cv = cov(f, m)
    raw = base + inter * ep
    half_raw = half0 + inter_hw * abs(ep) + abs(inter) * eprod_half(f, m)
    cent = base + inter * cv
    half_cent = half0 + inter_hw * abs(cv) + abs(inter) * cov_half(f, m)
    raw_contains = (raw - half_raw <= 0.0695) and (raw + half_raw >= 0.0685)
    cent_contains = (cent - half_cent <= 0.0695) and (cent + half_cent >= 0.0685)
    print(f"{label}: raw_pred={raw:.4f} raw_interval=[{raw-half_raw:.4f}, {raw+half_raw:.4f}] contains_ROA_mean={raw_contains} centred_product_pred={cent:.4f} centred_interval=[{cent-half_cent:.4f}, {cent+half_cent:.4f}] contains_ROA_mean={cent_contains}")
'''

res = subprocess.run([sys.executable, "-c", SCRIPT], capture_output=True, text=True)
print(res.stdout)
print(res.stderr, file=sys.stderr)
assert res.returncode == 0
STDOUT = res.stdout

def A(q, loc, kind="table"):
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

ticket1_anchors = [
    A("0.120 (0.051)*", "Table 2, Model I constant"),
    A("− 0.001 (0.000)**", "Table 2, Model I ESG score row"),
    A("− 0.261 (0.184)", "Table 2, Model II constant (the model that does reproduce the mean)"),
    A("− 0.004 (0.000)**", "Table 2, Model III S score row"),
    A("0.152 (0.094)*", "Table 2, Model IV C1 row, printed with a positive sign unlike Models I-III"),
    A("− 0.000 (0.000)*", "Table 2, Model IV G score row"),
    A("Number of observations (n) = 520; number of groups (multilatinas) = 104", "Table 2 footnote"),
    A("0.069", "Table 1, ROA mean"),
    A("Table 2 shows the results of the random efects regression", "Results text introducing Table 2 as random-effects regressions"),
]

ticket2_anchors = [
    A("13. C3 0.115 0.320 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053", "Table 1, row 13 C3, first correlations"),
    A("18. S23 0.058 0.233 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053", "Table 1, row 18 S23, first correlations repeating row 13"),
    A("− 0.118**", "Table 1, row 12 C2 correlation with C1 (printed -0.118, forced value -0.432)"),
    A("when a company is located in a speciic country and as 0 for", "Methods text defining the country dummy variables", "text"),
    A("15.38% utilities (S22)", "Text giving sector shares, contradicting Table 1 mean 0.115 for S22", "text"),
    A("6.73% transportation (S48)", "Text giving sector shares, contradicting Table 1 mean 0.048 for S48", "text"),
    A("Table 1 Correlation matrix and summary statistics", "Table 1 caption"),
    A("22.1% manufacturing (S31)", "Text giving sector shares", "text"),
]

ticket3_anchors = [
    A("− 0.006 (0.029)**", "Table 2, Model I S21 row"),
    A("− 0.002 (0.029)*", "Table 2, Model II S21 row"),
    A("0.152 (0.094)*", "Table 2, Model IV C1 row"),
    A("− 0.004 (0.014)***", "Table 3, Model VI S31 row"),
    A("0.008 (0.024)*", "Table 3, Model VI S48 row"),
    A("0.041 (0.014)***", "Table 3, Model VII LogSales row"),
    A("− 0.009 (0.006)***", "Table 4, Model 9 Lev row"),
    A("0.040 (0.013)***", "Table 4, Model 12 LogSales row"),
    A("0.021 (0.012)*", "Table 4, Model 10 GID row"),
    A("***p < 0.001; **p < 0.01; *p < 0.05", "Table 2 star legend (same thresholds in Tables 3 and 4)"),
    A("are robust standard errors", "Table 4 footnote stating parentheses are robust standard errors"),
    A("***p < 0.001, **p < 0.01, *p < 0.05", "Table 4 star legend"),
]

submission = {
    "ticket_decisions": [
        {
            "ticket_id": "tkt_85e64ffe51c9",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Confirmed by independent recomputation and a full-text search for a defence. Table 2 is explicitly a "
                "random-effects regression on a balanced panel (104 groups x 5 years = 520 firm-years, 2011-2015). For "
                "balanced random-effects GLS the quasi-demeaned intercept condition implies the original residuals sum "
                "to zero, so the fitted value at the Table 1 sample means must equal the ROA mean 0.069. Evaluating the "
                "printed coefficients at the printed means gives Model I 0.4348 with rounding interval [0.398, 0.472], "
                "Model II 0.0704 [0.037, 0.104], Model III -0.0887 [-0.126, -0.051] and Model IV 0.2531 [0.213, 0.293]; "
                "only Model II contains 0.069. No footnote, the Discussion or the Limitations mentions centring, "
                "rescaling or a different estimation sample, and Model II matching almost exactly on the raw variable "
                "scale rules out a rescaling defence. Substituting the text sector shares (S22 15.38%, S48 6.73%) for "
                "the misprinted Table 1 sector means moves the four predictions by at most 0.002 and changes nothing. "
                "At least one printed entry in each of Models I, III and IV is therefore wrong, so those headline ESG "
                "effects cannot be verified from the table as printed."
            ),
            "anchors": ticket1_anchors,
        },
        {
            "ticket_id": "tkt_12de4d736860",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Confirmed. In Table 1 the five sector rows S23, S31, S44, S48 and S52 repeat the correlations of the "
                "C3, C4, C5, S21 and S22 rows exactly for the first ten variables (50 of 50 identical values) despite "
                "different means and different meanings; two distinct binary variables cannot share all ten correlations "
                "to three decimals, so one block is a copy of the other. The sector-sector correlations in the "
                "continuation of Table 1 do match the values forced for mutually exclusive dummies using the printed "
                "sector means (for example S31-S21 -0.174 and S23-S22 -0.089), whereas the country-country values do "
                "not: the five country means sum to 0.999 for headquarters countries, which forces C1-C2 to -0.432 "
                "(printed -0.118) and C1-C4 to -0.475 (printed -0.174). The printed sector means also sum to only "
                "0.942 and contradict the text shares (utilities S22 15.38% in the text versus 0.115 in the table; "
                "transportation S48 6.73% versus 0.048). No footnote, appendix, Discussion or Limitations passage "
                "explains any of this; the text claim that the correlations are low enough to rule out collinearity "
                "therefore rests on a matrix that cannot be correct as printed."
            ),
            "anchors": ticket2_anchors,
        },
        {
            "ticket_id": "tkt_13ef16217d2a",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Confirmed under the tables' own star legends. Nothing in the text, footnotes or Discussion states "
                "one-tailed testing; Tables 2 and 3 define ***p<0.001, **p<0.01, *p<0.05 and Table 4 states that the "
                "parentheses are robust standard errors, so the implied test is coefficient divided by standard error "
                "against the usual two-sided thresholds (about 1.96, 2.58 and 3.29 at n=520). Allowing the full "
                "rounding allowance in the claimant's favour, the largest attainable ratios are still far below the "
                "claimed thresholds for the listed entries (for example Table 2 Model I S21 reaches only 0.23 against "
                "2.58 for **, Table 3 Model VI S31 reaches 0.33 against 3.29 for ***, and Table 4 Model 10 GID reaches "
                "1.87 against 1.96 for *). The core flaw survives even the strongest alternative defence: granting "
                "one-tailed thresholds (1.65, 2.33, 3.09) still leaves entries such as S21 in Table 2 Model I and S31 "
                "in Table 3 Model VI impossible by an order of magnitude. Mis-starred entries appear in all three "
                "regression tables, including the highlighted positive diversification effect in Model 10, so the "
                "significance labels cannot be taken at face value."
            ),
            "anchors": ticket3_anchors,
        },
    ],
    "new_meta_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "high",
            "title": "Tables 3 and 4 moderation coefficients also fail the sample-mean identity",
            "headline": "Tables 3 and 4 also do not add up to the sample's average return on assets",
            "impact_tier": "major",
            "claim_ids": ["C3", "C4"],
            "direction": "weakens",
            "summary": (
                "The same impossibility found in Table 2 extends to the financial-slack and geographic-diversification "
                "moderation models in Tables 3 and 4, which carry hypotheses H2-H2c and H3/H3a/H3c. Each table states "
                "n=520 and 104 groups, so on the balanced panel the printed coefficients evaluated at the sample means "
                "must reproduce the Table 1 ROA mean of 0.069; for interaction terms the mean of the product is "
                "mean(X)*mean(Z)+cov(X,Z), taken from Table 1 correlations and standard deviations. Under the model as "
                "described (raw multiplicative term; no centring is stated anywhere) the predictions are Model V 0.216, "
                "VI 0.261, VII 0.107 and VIII 0.176 in Table 3 and Models 9-12: 0.170, 0.153, 0.069 and 0.158 in Table 4. "
                "After allowing full rounding of every printed number, only Models VII and XI contain 0.069. Models VI "
                "and VIII (and Models 9, 10 and 12) still exclude 0.069 even under a centred-product variant that the "
                "paper never states. At least one printed coefficient in most moderation models is therefore wrong, and "
                "the headline moderation effects cannot be verified from Tables 3 and 4 as printed."
            ),
            "anchors": [
                A("− 0.178 (0.184)", "Table 3, Model V constant"),
                A("− 0.161 (0.162)", "Table 3, Model VI constant"),
                A("0.073 (0.019)***", "Table 3, Model VI S21 row"),
                A("− 0.239 (0.182)", "Table 3, Model VIII constant"),
                A("0.014 (0.003)***", "Table 3, Model VIII Slack row"),
                A("0.0005 (0.000)**", "Table 3, E score x slack row"),
                A("0.0005 (0.00)***", "Table 3, G score x slack row"),
                A("− 0.212 (0.186)", "Table 4, Model 9 constant"),
                A("− 0.288 (0.185)", "Table 4, Model 12 constant"),
                A("0.021 (0.012)*", "Table 4, Model 10 GID row"),
                A("Number of observations (n) = 520; number of groups (Multilatinas) = 104", "Table 3 footnote"),
                A("0.069", "Table 1, ROA mean"),
            ],
            "math_or_logic_trace": (
                "Step 1 (identity): balanced panel (104 firms x 5 years = 520) random-effects GLS residuals sum to "
                "zero, so const + sum(beta_k * mean_k) + beta_interaction * E[focal*moderator] must equal mean ROA "
                "0.069, with E[focal*moderator] = mean_focal*mean_moderator + corr*SD_focal*SD_moderator from Table 1 "
                "(for example E[ESG*Slack]=101.89, E[E*Slack]=92.85, E[G*Slack]=113.04, E[ESG*GID]=53.16, "
                "E[E*GID]=48.10, E[S*GID]=54.26, E[G*GID]=59.18). Step 2 (raw-product predictions with full rounding "
                "intervals): Table 3 V 0.2156 [0.1270,0.3041], VI 0.2613 [0.2463,0.2763], VII 0.1070 [0.0635,0.1506], "
                "VIII 0.1756 [0.1588,0.1924]; Table 4 Model 9 0.1698 [0.1061,0.2336], Model 10 0.1528 [0.1187,0.1868], "
                "Model 11 0.0687 [0.0280,0.1093], Model 12 0.1575 [0.1172,0.1978]. Only VII and XI contain 0.069. "
                "Step 3 (centring sensitivity): the paper never states centring, but replacing E[product] by "
                "cov(focal,moderator) (centred product, uncentred mains) gives VI 0.2143 [0.2039,0.2247], VIII 0.1177 "
                "[0.1065,0.1290], Model 9 0.1172 [0.0798,0.1546], Model 10 0.1054 [0.0950,0.1157] and Model 12 0.0991 "
                "[0.0880,0.1101], all still excluding 0.069, while VII and XI contain it under both readings. Model "
                "XI is the null S-by-GID model (H3b not supported), so the two models that reproduce the sample mean "
                "are exceptions, not the rule. The printed coefficient sets for the supported moderation models "
                "therefore cannot jointly be the estimates from the stated 520-observation sample."
            ),
            "verification_script": SCRIPT,
            "verification_stdout": STDOUT,
            "related_flag_ids": [],
        }
    ],
    "notes": (
        "Full-context defence search completed: Discussion and Limitations (sample geography and secondary-data "
        "subjectivity only), all table footnotes/star legends, and Methods (balanced 104x5 panel; no statement of "
        "centring or one-tailed testing; no replication files supplied). All three reviewer tickets were independently "
        "recomputed and are confirmed. One additional major flaw met the precision threshold: the Table 2 "
        "sample-mean inconsistency extends to most models in Tables 3 and 4, opened as a new meta ticket for claims "
        "C3 and C4."
    ),
}

out = pathlib.Path("/tmp/apr-swarm-work/paper_2c179f0c796e/data/papers/10_1007_s10551_019_04177_w_c9d4f4fd02/analysis/pkt_2c04626ca313_submission.json")
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", out)
