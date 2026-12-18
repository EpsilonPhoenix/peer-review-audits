import json, subprocess, sys, tempfile, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_51922e734367/data/papers/10_1126_science_aba1510_be5d0a48bc")
paper_text = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")
lines = paper_text.splitlines()

def L(substr):
    for ln in lines:
        if substr in ln:
            return ln.strip()
    raise ValueError(f"not found: {substr!r}")

def anchor(quote, location, kind="text"):
    assert quote in paper_text, f"anchor not verbatim in paper.md: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

kappa_script = '''# Numbers hardcoded from Table 1 of Podgorski & Berg (2020):
# Predicted <=10 ug/L row: TN=7710, FN=555. Predicted >10 ug/L row: FP=1394, TP=2037.
# Reported in Table 1: sensitivity 0.79, specificity 0.85, prevalence 0.22,
# balanced accuracy 0.82, PPV 0.59, NPV 0.93, Cohen's kappa 0.55.
TN, FP, FN, TP = 7710, 1394, 555, 2037
N = TN + FP + FN + TP
sensitivity = TP / (TP + FN)
specificity = TN / (TN + FP)
prevalence = (TP + FN) / N
balanced_accuracy = (sensitivity + specificity) / 2
ppv = TP / (TP + FP)
npv = TN / (TN + FN)
p_observed = (TP + TN) / N
p_expected = ((TP + FN) * (TP + FP) + (TN + FP) * (TN + FN)) / N**2
kappa = (p_observed - p_expected) / (1 - p_expected)
print(f"N = {N}")
print(f"sensitivity = {sensitivity:.6f} -> {round(sensitivity, 2)} (reported 0.79)")
print(f"specificity = {specificity:.6f} -> {round(specificity, 2)} (reported 0.85)")
print(f"prevalence = {prevalence:.6f} -> {round(prevalence, 2)} (reported 0.22)")
print(f"balanced accuracy = {balanced_accuracy:.6f} -> {round(balanced_accuracy, 2)} (reported 0.82)")
print(f"positive predictive value = {ppv:.6f} -> {round(ppv, 2)} (reported 0.59)")
print(f"negative predictive value = {npv:.6f} -> {round(npv, 2)} (reported 0.93)")
print(f"observed agreement p_o = {p_observed:.6f}")
print(f"expected agreement p_e = {p_expected:.6f}")
print(f"Cohen's kappa = {kappa:.6f} -> {round(kappa, 2)} (reported 0.55)")
print(f"kappa gap vs reported 0.55 = {kappa - 0.55:.6f}")
assert round(sensitivity, 2) == 0.79 and round(specificity, 2) == 0.85
assert round(prevalence, 2) == 0.22 and round(balanced_accuracy, 2) == 0.82
assert round(ppv, 2) == 0.59 and round(npv, 2) == 0.93
assert round(kappa, 2) == 0.57
print("All Table 1 statistics match at 2 d.p. except Cohen's kappa: 0.57 recomputed vs 0.55 reported.")
'''

# run standalone in isolated temp dir to capture exact stdout
with tempfile.TemporaryDirectory() as td:
    p = pathlib.Path(td) / "verify.py"
    p.write_text(kappa_script, encoding="utf-8")
    proc = subprocess.run([sys.executable, str(p)], cwd=td, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    kappa_stdout = proc.stdout.strip()
print(kappa_stdout)

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "Table 1 Cohen's kappa does not match the counts in Table 1",
        "headline": "Table 1 reports an agreement score of 0.55, but the counts in the same table give 0.57.",
        "impact_tier": "minor",
        "summary": "Recomputing every Table 1 statistic from the confusion-matrix counts (true negatives 7710, false positives 1394, false negatives 555, true positives 2037) reproduces all reported values at two decimal places: sensitivity 0.786 rounds to 0.79, specificity 0.847 to 0.85, prevalence 0.222 to 0.22, balanced accuracy 0.816 to 0.82, positive predictive value 0.594 to 0.59 and negative predictive value 0.933 to 0.93. Cohen's kappa, however, is 0.567109, which rounds to 0.57, not the reported 0.55 - a gap of 0.017, larger than the maximum 0.005 that rounding to two decimal places can explain. The same 0.55 figure is repeated in the text for the claim that reducing the predictors from 52 to 11 left kappa unchanged, so that part of the claim is also misstated for the final model. The error slightly understates agreement and does not by itself change any conclusion.",
        "claim_ids": ["C2", "C3"],
        "direction": "neutral",
        "anchors": [
            anchor(L("| Predicted As ≤ 10 μg/L | 7710"), "Table 1", "table"),
            anchor(L("| Predicted As > 10 μg/L | 1394"), "Table 1", "table"),
            anchor(L("Cohen’s kappa: 0.55"), "Table 1", "table"),
            anchor(L("statistic (0.55) remained unchanged"), "Results: Random forest modeling", "text"),
        ],
        "math_or_logic_trace": "From Table 1 counts TN=7710, FP=1394, FN=555, TP=2037 (N=11696): sensitivity=2037/2592=0.785880, specificity=7710/9104=0.846880, prevalence=2592/11696=0.221614, balanced accuracy=(0.785880+0.846880)/2=0.816380, PPV=2037/3431=0.593704, NPV=7710/8265=0.932849 - all round to the reported values. For kappa, observed agreement p_o=(7710+2037)/11696=9747/11696=0.833362; expected agreement p_e=((2592*3431)+(9104*8265))/11696^2=84137712/136796416=0.615058; kappa=(p_o-p_e)/(1-p_e)=0.567109, i.e. 0.57 at two decimal places, not 0.55. The reported 0.55 is also repeated in the Results text ('statistic (0.55) remained unchanged') for the 52-to-11 variable comparison, so both occurrences are inconsistent with Table 1's own counts.",
        "verification_script": kappa_script,
        "verification_stdout": kappa_stdout,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Random test split measures prediction inside sampled areas, not in unsampled areas",
        "headline": "The test measurements were picked at random from the same places as the training measurements, so the test does not show how well the map works in places with no measurements.",
        "impact_tier": "major",
        "summary": "The paper reports held-out performance in Table 1 (AUC 0.89, sensitivity 0.79, specificity 0.85 at a 0.50 cutoff) from a test set described as 20% of the data randomly selected while maintaining the relative distribution of high and low values. The training and test units are 1 km2 pixels averaged from the same compiled studies, so test pixels commonly lie in the same study areas and aquifers as nearby training pixels and share very similar soil, climate and terrain values. That design checks interpolation inside already-sampled areas. It does not check extrapolation to the data-poor areas the global map is used for - the paper itself names elevated-hazard areas where little concentration data exist, such as parts of Central Asia, the Sahel and the Arctic. No geographically blocked or leave-one-study/region-out validation is reported in the main text, so the Table 1 accuracy figures are expected to overstate accuracy in unsampled regions. This weakens the claim that the model predicts high and low arsenic well across the globe; it does not by itself overturn the map.",
        "claim_ids": ["C2", "C5"],
        "direction": "weakens",
        "anchors": [
            anchor(L("test dataset (20% of the data, which was"), "Results: Random forest modeling", "text"),
            anchor(L("randomly selected while maintaining the relative distribution"), "Results: Random forest modeling", "text"),
            anchor(L("resulted in more than 55,000 arsenic data points"), "Results: Random forest modeling", "text"),
            anchor(L("hazard where little concentration data exist"), "Results: Regions and populations at risk", "text"),
            anchor("AUC: 0.89", "Table 1", "table"),
        ],
        "math_or_logic_trace": "1) The modelling units are 1 km2 pixels averaged from nearly 80 studies (more than 55,000 points; Table 1's test total of 11,696 is exactly 20% of an implied 58,480 aggregated points). 2) The split is stated to be random selection maintaining the high/low distribution - i.e. pixels are assigned to train/test irrespective of location or source study. 3) Neighbouring pixels from the same study area share aquifer conditions and almost identical values of the smooth climate, soil and terrain predictors, so train and test pixels are not independent samples of new territory. 4) The resulting map is applied globally, including to areas the paper flags as having little concentration data. A random split therefore estimates accuracy for filling gaps inside sampled areas, which is an easier task than predicting in unsampled areas; the Table 1 figures (sensitivity 0.79, specificity 0.85, AUC 0.89) cannot be read as validated accuracy for those data-poor areas. The size of the optimism cannot be computed from the workspace files (no pixel coordinates or replication data are present), which is why this is classified major rather than critical.",
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Deep-water check is not shown to be free of deep training measurements",
        "headline": "Training data were screened only for measurements known to be deep, so training measurements with unknown depth could still have come from deep water.",
        "impact_tier": "major",
        "summary": "For modelling, the authors used groundwater samples 'not known to originate from greater than 100 m depth' - that screen removes samples known to be deep but keeps samples whose depth is unknown, and the Discussion notes that depth information is often not available. The deep-water check is then described as a model that 'was not trained on any measurements from these depths' applied to over 49,000 points from known depths greater than 100 m (average 562 m, standard deviation 623 m), performing 'quite well' with a single pooled AUC of 0.77. Unknown-depth training samples cannot be certified shallow, so the check is not a clean test of predicting a wholly unseen depth regime. In addition, one pooled ranking score over depths ranging from just over 100 m to kilometres, with no depth-band results reported in the Results text, does not by itself show that performance holds across deep ranges. This weakens the support for the deep-water claim (C4); the share of unknown-depth samples is not given in the main text, so the size of any contamination cannot be quantified here.",
        "claim_ids": ["C4", "C5"],
        "direction": "weakens",
        "anchors": [
            anchor(L("samples not known to originate from greater than 100 m depth"), "Results: Random forest modeling; Figure 1 caption", "text"),
            anchor(L("known depths greater than 100 m (average 562 m"), "Results: Random forest modeling", "text"),
            anchor(L("model was not trained on any measurements from these depths"), "Results: Random forest modeling", "text"),
            anchor("AUC of 0.77.", "Results: Random forest modeling", "text"),
            anchor(L("is often not available. As such, we have relied on a statistical analysis"), "Discussion", "text"),
        ],
        "math_or_logic_trace": "Training inclusion rule as stated: include a sample unless it is known to come from >100 m, i.e. included set = {known depth <=100 m} union {depth unknown}. The deep-validation set is {known depth >100 m}. The statement 'not trained on any measurements from these depths' requires the second component {depth unknown} to contain no truly deep (>100 m) samples. Nothing in the main text establishes that: the Discussion states depth information is often not available, and no count of unknown-depth training samples is given. Excluding known-deep samples therefore does not logically imply excluding all deep samples, so the deep test is not shown to be depth-clean. Separately, the only deep-performance figure reported in Results is one pooled AUC (0.77) over a very wide depth range (mean 562 m, SD 623 m); AUC is a ranking measure and a pooled value can mask poor performance in a depth sub-range, and no sensitivity, specificity or depth-stratified figures are given in the Results text to rule that out.",
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Tree vote shares are presented as probabilities without a calibration check",
        "headline": "The map calls the share of trees voting 'high arsenic' a probability, but no check is reported that places scored 0.80 are actually high about 80% of the time.",
        "impact_tier": "major",
        "summary": "Figure 2 is described as indicating the probability of arsenic exceeding 10 ug/L in a given 1 km2 cell, and the text explains that these probabilities are simply the average of the votes of 10,001 trees. A vote share is a model score; whether it matches the real-world frequency of high arsenic requires a calibration check comparing predicted scores with observed frequencies across the score range. The validations reported in the main text - AUC 0.89, which measures ranking, and sensitivity/specificity at a single 0.50 cutoff in Table 1 - do not provide that check: neither constrains whether a cell scored 0.80 is actually high about 80% of the time. No calibration or reliability assessment is reported in the main text. The map values are therefore validated, at most, as relative scores for ranking and classification, not as verified probabilities as labelled; this distorts the stated meaning of the hazard map even if its ranking remains useful.",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor(L("the probability of the concentration of arsenic in groundwater in a given 1 km2 cell exceeding"), "Results: Random forest modeling (Figure 2 description)", "text"),
            anchor(L("simply the average of the votes or predictions"), "Results: Random forest modeling", "text"),
            anchor(L("each tree casts a vote of 0 or 1"), "Results: Random forest modeling", "text"),
            anchor("AUC: 0.89", "Table 1", "table"),
            anchor("Sensitivity: 0.79", "Table 1", "table"),
        ],
        "math_or_logic_trace": "By the paper's own definition the mapped 'probability' is the fraction of 10,001 trees voting 1 (As >10 ug/L). Treating that fraction as an empirical probability requires calibration: for cells given score s, the observed fraction high should be approximately s, for all s. AUC depends only on the ordering of scores and is unchanged by any monotone re-scaling of the scores, so AUC=0.89 places no constraint on calibration. Sensitivity 0.79 and specificity 0.85 at the single 0.50 cutoff in Table 1 likewise only count cells above/below 0.50. Hence the reported validation cannot establish that the vote shares equal real-world frequencies, and no reliability-bin/calibration comparison is reported in the main text. The derivation 'vote share = probability of exceedance in the cell' is therefore unvalidated as stated.",
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed all Table 1 confusion-matrix statistics from TN=7710, FP=1394, FN=555, TP=2037 (sensitivity, specificity, balanced accuracy, prevalence, positive and negative predictive values): all match the reported two-decimal values except Cohen's kappa, which recomputes to 0.567109 (0.57) versus the reported 0.55 - see first ticket and its standalone verification script.",
        "Checked sample-size consistency: the Table 1 test total is 11,696, exactly 20% of 58,480 implied aggregated 1 km2 points, consistent with 'more than 55,000' in the Results and 'over 50,000' in the Abstract; no sample-size drift was found on this check.",
        "Checked the 52-to-11 predictor reduction arithmetic: (52-11)/52 = 78.8%, consistent with the text's 'reduced by nearly 80%'; the identical rounded AUC (0.89) for both models could not be recomputed from the single-cutoff Table 1 matrix and no flaw was asserted on that basis alone.",
        "Audited the train/test protocol in Results: Random forest modeling against the global extrapolation use of the map. The test set is described as randomly selected maintaining the high/low distribution, and the paper itself flags data-poor hazard areas; no geographically blocked or leave-one-study/region-out validation is reported in the main text (see spatial-split ticket).",
        "Compared the training inclusion rule ('not known to originate from greater than 100 m depth', Figure 1/Results) with the deep-validation statement ('not trained on any measurements from these depths') and with the Discussion statement that depth information is often not available (see deep-water ticket).",
        "Searched the main text for a calibration/reliability assessment of the vote-share probabilities (calibration, reliability bins across score ranges); none is reported - the validations given are AUC and sensitivity/specificity at a 0.50 cutoff in Table 1. AUC cannot be recomputed from a single-cutoff confusion matrix, so no inconsistency was asserted for AUC itself.",
        "Reviewed forensics.json (9 checks run, 0 flags) and claims C2-C5. No replication files are present in the workspace and supplementary Tables S1-S3 are referenced in the text but are not among the extracted workspace tables, so no ticket was based solely on their absence; the variable-selection timing and within-pixel averaging details could not be verified from the main text alone and no speculative ticket was opened on those points.",
        "Verified every EvidenceAnchor exact_quote occurs verbatim in the paper text before writing the submission, and ran the kappa verification script standalone (hardcoded Table 1 counts, no local file reads) capturing its exact stdout into the ticket.",
    ],
}

out = ROOT / "analysis/pkt_e1bf96534680_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out, "tickets:", len(tickets))
