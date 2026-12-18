import json, subprocess, sys
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_cf4a08a2b13d/data/papers/10_1016_j_jclinepi_2019_02_004_6bb11e60c0")
paper_text = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")

def anchor(quote, location, kind="text"):
    assert quote in paper_text, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind}

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, (r.stderr, script)
    return r.stdout.strip()

# ---- Scripts (standalone, hardcoded numbers from the paper) ----
script_equivalence = '''import math
# Paper: Abstract and Section 3.5 - low-risk pooled difference in logit(AUC)
# ML minus LR = 0.00, 95% CI -0.18 to 0.18 (145 comparisons).
# Question: what AUC gains remain inside that confidence interval?
def logit(p):
    return math.log(p / (1 - p))
def inv_logit(z):
    return 1 / (1 + math.exp(-z))
upper = 0.18
for base in [0.70, 0.75, 0.80, 0.90]:
    upper_auc = inv_logit(logit(base) + upper)
    print(f"baseline AUC {base:.2f}: +0.18 logit -> AUC {upper_auc:.4f}, gain {upper_auc - base:+.4f}")
print("The low-risk CI therefore includes AUC gains up to about +0.036 at baseline 0.70 and +0.027 at baseline 0.80.")
'''

script_weighting = '''import math
# Paper: Section 2.5 - meta-regression of logit(AUC) differences weighted by
# square root of validation sample size, clustered by paper.
# Paper: Section 3.1 - event rate range 0.002 to 0.50 across outcomes/studies.
# Paper: Figure 4 - Any ML vs LR: low-risk 0.00 (n=145), high-risk 0.34 (n=137),
# overall 0.25 (n=282); ANN vs LR: low -0.12 (n=27), high 0.71 (n=25), overall 0.47 (n=52).
# Hanley-McNeil standard error for a single AUC (precision component of an AUC):
def hanley_se(auc, n_events, n_nonevents):
    q1 = auc / (2 - auc)
    q2 = 2 * auc * auc / (1 + auc)
    var = (auc * (1 - auc) + (n_events - 1) * (q1 - auc * auc) + (n_nonevents - 1) * (q2 - auc * auc)) / (n_events * n_nonevents)
    return math.sqrt(var)
# Two validation sets, both AUC = 0.80. First is large but rare-event (0.2% events,
# within the paper's reported 0.002-0.50 event-rate range); second is smaller and balanced.
se_large = hanley_se(0.80, 20, 9980)    # N=10000, 20 events
se_small = hanley_se(0.80, 250, 250)    # N=500, 250 events
print(f"large rare-event set: N=10000 events=20 sqrt(N) weight={math.sqrt(10000):.2f} SE={se_large:.4f} inverse-variance={1/se_large**2:.1f}")
print(f"smaller balanced set: N=500 events=250 sqrt(N) weight={math.sqrt(500):.2f} SE={se_small:.4f} inverse-variance={1/se_small**2:.1f}")
print(f"paper sqrt(N) weighting favours the large set by {math.sqrt(10000)/math.sqrt(500):.2f}x")
print(f"inverse-variance precision favours the balanced set by {(1/se_small**2)/(1/se_large**2):.2f}x")
# Count-weighted benchmarks from Figure 4 strata vs reported overall estimates:
print(f"Any ML count-weighted strata mean = {(145*0.00 + 137*0.34)/282:.3f} vs reported overall 0.25")
print(f"ANN count-weighted strata mean = {(27*(-0.12) + 25*0.71)/52:.3f} vs reported overall 0.47")
'''

script_subgroups = '''import math
# Paper: Figure 4 (high-risk panel) - ANN vs LR 0.71 (95% CI 0.55;0.88), n=25;
# Other ML vs LR 0.31 (95% CI 0.15;0.47), n=40.
# Paper: Figure 4 (overall panel) - ANN vs LR 0.47 (0.32;0.62); SVM vs LR 0.24 (0.10;0.39).
# Paper: Section 3.5 text - non-tree ML algorithm results were described as similar.
# Derive SEs from CI widths, SE = (upper-lower)/(2*1.96), then indirect differences.
def se(lo, hi):
    return (hi - lo) / (2 * 1.96)
def diff(e1, lo1, hi1, e2, lo2, hi2, label):
    d = e1 - e2
    sd = math.sqrt(se(lo1, hi1)**2 + se(lo2, hi2)**2)
    overlap = not (hi2 < lo1 or hi1 < lo2)
    print(f"{label}: diff={d:.2f} SE_diff={sd:.3f} approx 95% CI {d-1.96*sd:.2f} to {d+1.96*sd:.2f} CIs overlap={overlap}")
diff(0.71, 0.55, 0.88, 0.31, 0.15, 0.47, "high-risk ANN vs Other ML")
diff(0.47, 0.32, 0.62, 0.24, 0.10, 0.39, "overall ANN vs SVM")
print("High-risk ANN and Other ML confidence intervals do not overlap (0.55 above 0.47).")
'''

script_many_predictors = '''import math
# Paper: Discussion - all 23 comparisons with >100 predictors, from 7 studies,
# were at high risk of bias; median AUC difference (ML minus LR) = -0.005.
# Paper: main pooled analysis (Abstract, Section 3.5, Figure 4) uses logit(AUC)
# differences, e.g. high-risk pooled logit difference +0.34.
comparisons = 23
studies = 7
print(f"comparisons per study = {comparisons}/{studies} = {comparisons/studies:.2f}")
def logit(p):
    return math.log(p / (1 - p))
# The -0.005 figure is on the raw AUC scale, unlike the logit-scale pooled effects.
print(f"raw -0.005 at baseline AUC 0.80 equals logit difference {logit(0.80-0.005)-logit(0.80):.3f}")
print("A comparison-level median over 23 clustered comparisons from 7 studies, with no interval,")
print("is not the clustered, weighted meta-regression used for the main pooled estimates.")
'''

script_table_a17 = '''# Paper: Table A.17 - study-level header N=71.
# Variable selection row: 24 (32) at study level; 39 (14) at comparison level (N=282).
print(f"24/71 = {24/71*100:.1f}% -> rounds to 34%, not 32%")
print(f"23/71 = {23/71*100:.1f}% -> rounds to 32%")
print(f"comparison level check: 39/282 = {39/282*100:.1f}% -> rounds to 14% (matches)")
print("Either the count 24 or the percentage 32% in Table A.17 is misreported.")
'''

scripts = {
    "equivalence": script_equivalence,
    "weighting": script_weighting,
    "subgroups": script_subgroups,
    "many": script_many_predictors,
    "a17": script_table_a17,
}
stdouts = {k: run(v) for k, v in scripts.items()}
for k, v in stdouts.items():
    print(f"--- {k} ---\n{v}\n")

tickets = [
    {
        "violation_type": "non_significant_spin",
        "severity": "high",
        "title": "Low-risk result is framed as no benefit although its interval allows a meaningful machine-learning advantage",
        "headline": "Finding no average difference does not prove the two methods perform equally",
        "impact_tier": "major",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": (
            "In the Abstract and Section 3.5, the pooled difference in logit(AUC) between machine learning (ML) and "
            "logistic regression (LR) in low-risk-of-bias comparisons is 0.00 with a 95% confidence interval from -0.18 to 0.18 "
            "(145 comparisons), and the title and Key Findings present this as no performance benefit and similar performance "
            "in fair comparisons. No equivalence margin was specified or tested. The upper end of the interval, +0.18 on the "
            "logit scale, corresponds to AUC gains of roughly +0.036 at a baseline AUC of 0.70, +0.032 at 0.75, +0.027 at 0.80 "
            "and +0.015 at 0.90, so the data remain compatible with a potentially useful ML advantage as well as with no "
            "difference. The supported statement is the Abstract conclusion's hedge that no evidence of superior ML performance "
            "was found, not demonstrated equality or absence of benefit."
        ),
        "anchors": [
            anchor("For 145 comparisons at low risk of bias, the difference in logit(AUC) between LR and ML was 0.00",
                   "Abstract, low-risk-of-bias pooled result"),
            anchor("(95% confidence interval, -0.18 to 0.18). For 137 comparisons at high risk of bias, logit(AUC) was 0.34",
                   "Abstract, low-risk and high-risk pooled results"),
            anchor("A systematic review shows no performance benefit of machine learning over logistic regression for clinical prediction models",
                   "Title"),
            anchor("Conclusions: We found no evidence of superior performance of ML over",
                   "Abstract conclusions"),
        ],
        "math_or_logic_trace": (
            "Convert the interval upper limit back to the AUC scale with AUC_new = logistic(logit(AUC_baseline) + 0.18). "
            "This gives gains of +0.0364, +0.0322, +0.0273 and +0.0151 at baseline AUCs of 0.70, 0.75, 0.80 and 0.90 "
            "respectively (see verification script). Because the interval includes +0.18 logit, equivalence to zero within "
            "any margin tighter than 0.18 logit is not established, and no equivalence margin is reported in Section 2.5 "
            "or the Abstract. A non-significant average difference is therefore spun into a no-benefit/equality claim."
        ),
        "verification_script": script_equivalence,
        "verification_stdout": stdouts["equivalence"],
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Weighting by the square root of validation sample size does not measure the precision of an AUC difference",
        "headline": "The pooling weights reward large datasets even when they contain very few outcome events",
        "impact_tier": "major",
        "claim_ids": ["C1", "C4"],
        "direction": "weakens",
        "summary": (
            "Section 2.5 pools logit(AUC) differences with a random-effects meta-regression clustered by paper but weighted "
            "by the square root of the validation sample size, with no within-comparison standard errors. The precision of "
            "an AUC depends on the numbers of events and non-events (and on the AUC value and pairing), not on total sample "
            "size alone. The paper itself reports event rates ranging from 0.002 to 0.50, so a very large validation set can "
            "contain far fewer informative events than a smaller balanced set yet receive a much larger weight: at AUC 0.80, "
            "a set of 10,000 patients with only 20 events has a Hanley-McNeil standard error of about 0.060, versus about "
            "0.020 for a balanced set of 500 with 250 events, but square-root weighting favours the large rare-event set by "
            "4.47 times while inverse-variance precision favours the balanced set by about 9.1 times. Each comparison is "
            "also weighted separately, so the same validation sample reused across multiple algorithms, outcomes or subgroups "
            "within a paper multiplies that paper's weight, and no comparison-level weights, heterogeneity estimate or "
            "weighting sensitivity analysis is reported. Consistently, the Figure 4 overall estimates sit systematically "
            "closer to the high-risk stratum than the comparison counts imply (for example any-ML overall 0.25 versus a "
            "count-weighted strata mean of 0.165, and ANN overall 0.47 versus 0.279), showing that opaque weights rather "
            "than counts drive the headline pooled numbers."
        ),
        "anchors": [
            anchor("meta-regression of the difference between logit-transformed AUC using a random effect model to",
                   "Section 2.5 Data analysis"),
            anchor("take clustering of comparisons by paper into account, and weighted by the square root of the",
                   "Section 2.5 Data analysis"),
            anchor("validation sample size. Logit(AUC) was used to circumvent the bounded nature of the AUC [26].-",
                   "Section 2.5 Data analysis"),
            anchor("rate was 0.18 (range 0.002-0.50). We defined the number of events as the number of participants in",
                   "Section 3.1 General study characteristics, event rate range"),
            anchor("paper as a result of implementing multiple ML algorithms, developing models for more than one",
                   "Section 2.5 Data analysis, multiple comparisons within a paper"),
        ],
        "math_or_logic_trace": (
            "Hanley-McNeil variance for one AUC uses Q1=AUC/(2-AUC) and Q2=2*AUC^2/(1+AUC) with the event and non-event "
            "counts. At AUC=0.80: 20 events/9,980 non-events gives SE=0.0597 and inverse variance 281, while 250/250 gives "
            "SE=0.0198 and inverse variance 2,550. Square-root-of-N weights are 100.00 versus 22.36, favouring the "
            "rare-event set 4.47-fold, exactly opposite to precision weighting (9.08-fold the other way) - a roughly "
            "40-fold misweighting for this pair. Paired AUC-difference precision additionally depends on the correlation "
            "between the two models' AUCs, which was not extracted. Figure 4 count benchmarks: any-ML (145*0.00+137*0.34)/282="
            "0.165 versus reported overall 0.25; ANN (27*(-0.12)+25*0.71)/52=0.279 versus reported 0.47 (verification script)."
        ),
        "verification_script": script_weighting,
        "verification_stdout": stdouts["weighting"],
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "The five-item low-risk label omits penalisation, nonlinear effects and interactions in the logistic model",
        "headline": "Comparisons labelled low-risk were not checked for handicaps in how logistic regression was built",
        "impact_tier": "major",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": (
            "A comparison was labelled low risk of bias only if all five signaling items were answered 'no', with 'unclear' "
            "counted as high risk (Section 2.4). The Discussion concedes that these items did not address whether LR models "
            "were penalized or included nonlinear and/or interaction effects, even though the paper notes that assuming "
            "additivity can reduce regression performance. A comparison pitting a plain linear main-effects LR against a "
            "flexible ML algorithm (or a tuned penalized LR against default-setting ML) can therefore still be labelled "
            "low-risk, and the Key Findings describe the low-risk stratum as 'fair comparisons'. The label also merges "
            "poorly reported comparisons ('unclear') with demonstrably biased ones ('yes') in the high-risk group, so the "
            "low-versus-high contrast mixes reporting clarity with actual bias and is not adjusted for algorithm mix or "
            "sample size. The headline fair-comparison interpretation of the 0.00 low-risk estimate is thus not secured "
            "by the paper's own risk-of-bias definition."
        ),
        "anchors": [
            anchor("similar when fair comparisons were made; ML performance was higher in comparisons that",
                   "Key Findings, fair comparisons statement"),
            anchor("one item, we assumed high risk of bias. We also summarized the signaling items for each study as a",
                   "Section 2.4 Data extraction and risk of bias"),
            anchor("items did not address whether LR models were penalized or included nonlinear and/or interaction",
                   "Discussion section 4, scope of the five signaling items"),
            anchor("additivity will reduce the performance of regression, although this may depend on sample size.",
                   "Discussion section 4, linearity caveat for regression"),
        ],
        "math_or_logic_trace": (
            "Logical chain: (1) Low risk is defined exclusively by five items (Section 2.4). (2) The authors state those "
            "items omit penalisation and nonlinear/interaction specification for LR (Discussion). (3) Implementation "
            "choices for the LR arm are therefore free to vary systematically within the low-risk stratum, so 'low risk' "
            "does not identify a fair LR-versus-ML implementation comparison. (4) 'Unclear' reporting is pooled with "
            "confirmed bias in the high-risk stratum, so the stratum contrast also captures reporting quality. The "
            "0.00 estimate consequently cannot be read as the effect in verified fair comparisons."
        ),
        "related_flag_ids": [],
    },
    {
        "violation_type": "multiple_comparisons",
        "severity": "medium",
        "title": "Claim that non-tree algorithms performed similarly is unsupported and partly contradicted in Figure 4",
        "headline": "Different machine-learning methods were called similar even where their intervals do not overlap",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "Section 3.5 states that trees had worse performance than other ML algorithms and that otherwise results for "
            "different ML algorithms were similar. Figure 4 does not support blanket similarity: in the high-risk panel, "
            "ANN versus LR is 0.71 (95% CI 0.55 to 0.88, 25 comparisons) while Other ML versus LR is 0.31 (0.15 to 0.47, "
            "40 comparisons), and the two intervals do not overlap. Deriving standard errors from the interval widths "
            "gives an indirect difference of 0.40 logit units (approximately 0.17 to 0.63 under independence of the "
            "separate subgroup fits). Overall, ANN (0.47) also sits well above SVM (0.24). No test of subgroup "
            "differences or interaction, and no handling of the 15 overall/low-risk/high-risk by algorithm estimates, "
            "is reported. The similarity claim therefore overstates homogeneity among the non-tree algorithms, at least "
            "in the high-risk stratum."
        ),
        "anchors": [
            anchor("worse performance than other ML algorithms. Otherwise, results for different ML algorithms were",
                   "Section 3.5 Comparison between performance of LR and ML"),
            anchor("0.71 (0.55;0.88)", "Figure 4, high-risk ANN vs LR estimate"),
            anchor("0.31 (0.15;0.47)", "Figure 4, high-risk Other ML vs LR estimate"),
            anchor("0.47 (0.32;0.62)", "Figure 4, overall ANN vs LR estimate"),
            anchor("0.24 (0.10;0.39)", "Figure 4, overall SVM vs LR estimate"),
        ],
        "math_or_logic_trace": (
            "SE = (upper-lower)/(2*1.96). High-risk ANN: SE=(0.88-0.55)/3.92=0.084; Other ML: SE=(0.47-0.15)/3.92=0.082; "
            "difference 0.71-0.31=0.40 with SE_diff=sqrt(0.084^2+0.082^2)=0.117, approximate 95% CI 0.17 to 0.63, and the "
            "intervals [0.55,0.88] and [0.15,0.47] are disjoint. Overall ANN versus SVM difference is 0.47-0.24=0.23 "
            "(verification script). Separate subgroup fits share papers and LR comparators, so the independence "
            "calculation is approximate, but non-overlap of 95% intervals is conservative descriptive evidence against "
            "equality; no formal interaction test was reported to justify 'similar'."
        ),
        "verification_script": script_subgroups,
        "verification_stdout": stdouts["subgroups"],
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "More-than-100-predictors claim rests on an unweighted median of clustered comparisons with no uncertainty",
        "headline": "The many-predictor conclusion rests on a single median from a handful of studies",
        "impact_tier": "minor",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": (
            "The Discussion argues that even with more than 100 predictors there is no support for an ML advantage, "
            "because all 23 identified comparisons (from seven studies) were at high risk of bias and their median AUC "
            "difference was -0.005. Unlike the main analysis, this figure is an unweighted median on the raw AUC scale "
            "over 23 clustered comparisons (about 3.29 per study), reported with no confidence interval, weighting, "
            "clustering adjustment or comparison against high-risk comparisons with fewer predictors, even though the "
            "paper's pooled high-risk logit effect is +0.34. A comparison-level median can be dominated by whichever "
            "studies contribute the most comparisons and discards magnitude and precision information. It is a "
            "description of those 23 comparisons, not evidence that many-predictor settings show no ML advantage."
        ),
        "anchors": [
            anchor("Unfortunately, all 23 comparisons that we identified from the seven included studies with >100",
                   "Discussion section 4, more-than-100-predictors comparisons"),
            anchor("predictors were at high risk of bias. Nevertheless, their median AUC difference was -0.005. In",
                   "Discussion section 4, median AUC difference"),
        ],
        "math_or_logic_trace": (
            "23 comparisons / 7 studies = 3.29 comparisons per study, so the median is a comparison-level statistic over "
            "clustered data, not a study-level or precision-weighted estimate. The -0.005 is on the raw AUC-difference "
            "scale (equal to about -0.031 logit at a baseline AUC of 0.80), whereas every headline pooled estimate in "
            "the Abstract, Section 3.5 and Figure 4 is on the logit scale with paper clustering and sample-size weights. "
            "Switching estimand, scale and weighting for this subgroup, with no interval, cannot support the "
            "contradiction claim made for many-predictor settings (verification script)."
        ),
        "verification_script": script_many_predictors,
        "verification_stdout": stdouts["many"],
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "Table A.17 study-level variable-selection percentage does not match its count",
        "headline": "One percentage in the bias table does not match its count",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "neutral",
        "summary": (
            "Table A.17 lists variable selection as unclear or bias present in 24 studies (32%) at study level, under a "
            "header of N=71 studies. But 24/71 = 33.8%, which rounds to 34%, not 32%; 32% would correspond to 23/71. "
            "The comparison-level entry in the same row (39/282 = 13.8%, shown as 14%) and the other study-level "
            "percentages in the table round correctly, isolating this cell. Either the count or the percentage is "
            "misreported. This is a localised descriptive error in the audit trail for the bias stratification and does "
            "not by itself change the Figure 4 pooled estimates, hence minor."
        ),
        "anchors": [
            anchor("Table A.17. Overview of the bias items for the 71 studies and the 282 comparisons. The table",
                   "Table A.17 caption"),
            {"exact_quote": "24 (32)", "location": "Table A.17, Variable selection row, study-level column", "source_kind": "table"},
        ],
        "math_or_logic_trace": (
            "24/71*100 = 33.8%, rounding to 34%, not the printed 32% (23/71*100 = 32.4%, which would round to 32%). "
            "Cross-check in the same row: 39/282*100 = 13.8%, rounding to the printed 14%. The verification script "
            "prints all three values."
        ),
        "verification_script": script_table_a17,
        "verification_stdout": stdouts["a17"],
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed Figure 4 comparison counts: overall subgroups 42+59+43+52+86=282, low-risk 16+39+17+27+46=145, high-risk 26+20+26+25+40=137, and 145+137=282; all consistent.",
        "Checked all 18 Figure 4 estimates for interval symmetry around the point estimate; midpoints match estimates within rounding (at most 0.005).",
        "Derived standard errors from every Figure 4 interval width and compared low-risk versus high-risk differences and cross-algorithm differences; no such tests are reported in the paper.",
        "Recomputed count-weighted averages of the low- and high-risk stratum estimates for every Figure 4 row and compared them with the reported overall estimates; discrepancies ranged from +0.03 (SVM) to +0.19 (ANN), all toward the high-risk stratum.",
        "Converted the low-risk 95% interval (+/-0.18 logit) back to AUC gains at baseline AUCs 0.70-0.90 to test the no-benefit/equality framing.",
        "Ran Hanley-McNeil precision calculations showing that square-root-of-validation-size weights can favour a large rare-event validation set over a smaller balanced set contrary to inverse-variance precision, using event rates inside the paper's reported 0.002-0.50 range.",
        "Verified Table A.17 percentages for all five bias items at study (N=71) and comparison (N=282) level; only the study-level variable-selection cell (24 shown as 32%) is inconsistent.",
        "Checked descriptive totals in the pooled-effect sections: 145/282 = 51% low-risk, 64/71 = 90% AUC reporting, and 58 papers contributing comparisons plus 13 explained non-contributing papers = 71 studies; all consistent.",
        "Searched the full text for heterogeneity statistics, interaction or subgroup-difference tests, p-values, software and model specification details for the meta-regression; none are reported.",
        "Triaged the forensics sample_drift flag (282 to 10) as a false alarm: the n=10 in Section 3.2 is the number of studies using a Gaussian kernel for support vector machines, not an analysis sample size."
    ],
}

out = ROOT / "analysis/pkt_4226f659dc59_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(tickets)} tickets")
