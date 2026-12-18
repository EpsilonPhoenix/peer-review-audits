import json, subprocess, pathlib
root = pathlib.Path('/tmp/apr-swarm-work/paper_77f5287fc55d/data/papers/10_1016_j_landig_2025_100916_85ed305780')
paper_text = (root/'parsed/paper.md').read_text(encoding='utf-8')
table1_text = (root/'parsed/tables/table_1.json').read_text(encoding='utf-8')

def script_info(name):
    code = (root/'analysis'/name).read_text(encoding='utf-8')
    out = subprocess.run(['python3', str(root/'analysis'/name)], capture_output=True, text=True, check=True)
    return code, out.stdout.rstrip('\n')

def anchor(quote, location, kind, path):
    assert quote in paper_text or quote in table1_text, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": path}

s1, o1 = script_info('script_logloss.py')
s2, o2 = script_info('script_recal.py')
s3, o3 = script_info('script_ec.py')

ticket1 = {
  "violation_type": "table_arithmetic_error",
  "severity": "medium",
  "title": "Logloss after recalibration in Table 1 is inconsistent with loglikelihood and its own interval",
  "headline": "The after-recalibration logloss in Table 1 sits outside its own confidence interval and disagrees with the paired loglikelihood row.",
  "impact_tier": "minor",
  "claim_ids": ["C4"],
  "direction": "weakens",
  "summary": "In Table 1 the logloss after recalibration is reported as 377 with a 95% interval from 307 to 368, so the estimate lies above its own upper limit. Logloss is the negative loglikelihood, and the same table reports loglikelihood after recalibration as -337 (-368 to -307), which implies a logloss of 337 inside the interval. Before recalibration the two rows obey this identity exactly (370 and -370). As printed, the logloss row even appears to worsen after recalibration (370 to 377), contradicting the text statement that all strictly proper measures improved, although the corrected value 337 would improve.",
  "anchors": [
    anchor("377 (307 to 368)", "Table 1, Logloss or cross entropy row, after recalibration", "table", "parsed/tables/table_1.json"),
    anchor("−337 (−368 to −307)", "Table 1, Loglikelihood row, after recalibration", "table", "parsed/tables/table_1.json"),
    anchor("negative loglikelihood", "Overall performance section, definition of logloss", "text", "parsed/paper.md"),
    anchor("All strictly proper measures improved after recalibration.", "Results after recalibration section", "text", "parsed/paper.md")
  ],
  "math_or_logic_trace": "Logloss (total) = -loglikelihood by definition, stated in the Overall performance section. Table 1 after recalibration: loglikelihood = -337, so logloss must be 337, and negating the loglikelihood interval (-368 to -307) gives (307 to 368), exactly the interval printed on the logloss row. The printed logloss point estimate 377 therefore (i) lies outside its own interval 307 to 368, (ii) differs from the implied value by 40, and (iii) reverses the direction of change from before recalibration (370 to a corrected 337 is an improvement; 370 to 377 as printed is a worsening). Before recalibration -(-370)=370 matches the reported logloss, confirming the identity and isolating the error to the single after-recalibration cell.",
  "verification_script": s1,
  "verification_stdout": o1,
  "related_flag_ids": []
}

ticket2 = {
  "violation_type": "other",
  "severity": "high",
  "title": "Recalibrated performance is evaluated on the same dataset used to fit recalibration, with bootstrap intervals that do not refit it",
  "headline": "The recalibrated model is tested on the same women used to fit it, so its perfect calibration scores are guaranteed rather than independently validated.",
  "impact_tier": "major",
  "claim_ids": ["C4"],
  "direction": "weakens",
  "summary": "The Methods describe fitting logistic recalibration on the TransIOTA dataset and the Results then evaluate the recalibrated probabilities in that same validation dataset, with no split-sample or cross-validation described and no statement that recalibration is refitted inside the bootstrap samples. A logistic recalibration fitted by maximum likelihood on the same outcomes necessarily yields an observed-to-expected ratio of exactly 1.000, a calibration intercept of 0.000 and a calibration slope of 1.000, which are precisely the after-recalibration values in Table 1. It also necessarily improves loglikelihood because the original probabilities are nested inside the recalibration model. The bootstrap intervals for the after-recalibration column therefore treat the fitted recalibration as fixed and omit recalibration-fitting uncertainty; a visible symptom is that the ECE after recalibration is reported as 0.017 while its interval is 0.019 to 0.050, excluding the estimate. The after-recalibration improvements are thus in-sample illustrations, not validated performance on new patients.",
  "anchors": [
    anchor("we fitted a logistic regression model of the outcome on the", "Methods section, logistic recalibration description", "text", "parsed/paper.md"),
    anchor("logit of the estimated event probability", "Methods section, logistic recalibration description", "text", "parsed/paper.md"),
    anchor("bootstrap method on 1000 bootstrap samples.", "Methods section, confidence interval description", "text", "parsed/paper.md"),
    anchor("calibration plot is closer to the diagonal after recalibration in", "Results after recalibration section", "text", "parsed/paper.md"),
    anchor("the validation dataset. Table 1 provides all performance", "Results after recalibration section", "text", "parsed/paper.md"),
    anchor("0⋅017 (0⋅019 to 0⋅050)", "Table 1, ECE row, after recalibration", "table", "parsed/tables/table_1.json"),
    anchor("1⋅000 (0⋅955 to 1⋅046)", "Table 1, O:E ratio row, after recalibration", "table", "parsed/tables/table_1.json"),
    anchor("0⋅000 (−0⋅180 to 0⋅184)", "Table 1, Calibration intercept row, after recalibration", "table", "parsed/tables/table_1.json"),
    anchor("1⋅000 (0⋅892 to 1⋅126)", "Table 1, Calibration slope row, after recalibration", "table", "parsed/tables/table_1.json")
  ],
  "math_or_logic_trace": "Write the recalibrated logit as a + b*logit(p_old), fitted by maximum likelihood to the same (outcome, p_old) pairs later used for evaluation. The score equations are sum(y - p_new) = 0 and sum((y - p_new)*logit(p_old)) = 0. The first equation gives sum(p_new) = sum(y), hence O:E = sum(y)/sum(p_new) = 1 exactly. The offset calibration-intercept model logit = alpha + logit(p_new) has score sum(y - sigmoid(alpha + logit(p_new))) = 0 at alpha = 0 by the first equation, hence intercept 0. The calibration-slope model alpha + beta*logit(p_new) spans the same affine family in logit(p_old) as the recalibration model itself, whose optimum is p_new, hence alpha = 0 and beta = 1. The original probabilities correspond to the nested special case a = 0, b = 1, so the maximized loglikelihood after recalibration can only improve. Table 1's exact after-recalibration values (O:E 1.000, intercept 0.000, slope 1.000) are therefore algebraic consequences of same-data fitting, not empirical validation. Holding the fitted recalibrated probabilities fixed while bootstrapping, as described, omits the variability of (a, b) and of the in-sample optimism; for the grouped ECE (a mean of absolute group errors, which is positively biased under resampling when the probabilities were tailored to the original sample) the bootstrap distribution shifts upward, producing the printed interval 0.019 to 0.050 that excludes the point estimate 0.017.",
  "verification_script": s2,
  "verification_stdout": o2,
  "related_flag_ids": []
}

ticket3 = {
  "violation_type": "math_derivation_error",
  "severity": "high",
  "title": "Expected cost mixes normalised and unnormalised scales, and Figure 4C default-strategy lines are on the wrong scale",
  "headline": "Expected cost is reported on two scales differing by a factor of ten, and Figure 4C compares the model with incorrectly scaled default strategies.",
  "impact_tier": "major",
  "claim_ids": ["C5"],
  "direction": "weakens",
  "summary": "The text describes normalised misclassification costs summing to 1 (false-negative cost 0.9, false-positive cost 0.1) and states that for a normalised false-negative cost of 0.9 the expected cost was minimised to 0.35 at a threshold of 0.06. With normalised weights this cannot be a minimum: at the paper's own threshold of 0.1 the confusion counts (20 false negatives and 164 false positives among 894 women) already give a normalised expected cost of (0.9*20 + 0.1*164)/894 = 0.038, and a minimum over thresholds must be no larger. The Table 1 value 0.355 is on the unnormalised 9-to-1 cost scale, ten times the normalised scale used for the model curve in Figure 4C (about 0.035 at the same cost). Figure 4C's reference lines for treating everyone and treating no one are likewise scaled up relative to the model curve on the same axes: at a normalised false-negative cost of 0.9 the correct normalised costs are about 0.051 for treat-all and 0.437 for treat-none, whereas the plotted treat-none line reaches the top of the axis (0.5) already near a cost of 0.47, where the correct value is only about 0.23. The ordering against the default strategies remains favourable to the model, but the cost scale and the margins shown are distorted.",
  "anchors": [
    anchor("to sum to 1, we can plot expected cost for a range of reasonable", "Clinical utility section, normalising misclassification costs", "text", "parsed/paper.md"),
    anchor("of a false negative of 0⋅9, expected cost was minimised to", "Clinical utility section, ADNEX case-study expected-cost result", "text", "parsed/paper.md"),
    anchor("0⋅35 at t=0⋅06.", "Clinical utility section, ADNEX case-study expected-cost result", "text", "parsed/paper.md"),
    anchor("0⋅355 (0⋅274 to 0⋅376)**", "Table 1, Expected cost row", "table", "parsed/tables/table_1.json"),
    anchor("414 had a malignant tumour (true positive) and", "Classification measures section, confusion counts at t=0.1", "text", "parsed/paper.md"),
    anchor("164 had a benign tumour (false positive). The remaining", "Classification measures section, confusion counts at t=0.1", "text", "parsed/paper.md"),
    anchor("benign tumour (true negative) and 20 had a malignant", "Classification measures section, confusion counts at t=0.1", "text", "parsed/paper.md"),
    anchor("expected cost for the ADNEX model", "Figure 4 caption", "text", "parsed/paper.md")
  ],
  "math_or_logic_trace": "With costs normalised to sum to 1, normalised expected cost at threshold t is EC(t) = (0.9*FN(t) + 0.1*FP(t))/N. The paper reports FN = 20 and FP = 164 at t = 0.1 with N = 894 (434 malignant, 460 benign), giving EC(0.1) = 34.4/894 = 0.03848. Expected cost is defined as the minimum over thresholds, so the minimised normalised value must satisfy min_t EC(t) <= 0.03848 < 0.35, contradicting the text statement that the minimised value at normalised false-negative cost 0.9 is 0.35. On the unnormalised 9-to-1 scale the same counts give (9*20 + 164)/894 = 0.3848 at t = 0.1, consistent with a minimised unnormalised value near the Table 1 entry 0.355; the normalised minimised value is that divided by (9+1) = 10, i.e. about 0.0355, matching the Figure 4C model curve but not the text/Table scale. For the default strategies at normalised false-negative cost 0.9: treat-all has FN = 0, FP = 460, so EC = 0.1*460/894 = 0.0515; treat-none has FN = 434, FP = 0, so EC = 0.9*434/894 = 0.4369. In Figure 4C the treat-none line instead reaches the axis maximum 0.5 near a normalised cost of 0.47 (correct value 0.47*434/894 = 0.228) and the treat-all line near cost 0.9 sits near 0.09 rather than 0.0515, i.e. both reference lines are inflated by roughly a factor of two relative to the normalised model curve drawn on the same axes.",
  "verification_script": s3,
  "verification_stdout": o3,
  "related_flag_ids": []
}

submission = {
  "new_tickets": [ticket1, ticket2, ticket3],
  "clean_audit_summary": None,
  "checks_performed": [
    "Triaged the sample-size flag and dismissed it as a false positive: 5909 is the historic ADNEX development cohort, 894 women (434 malignant, 460 benign) is the TransIOTA external-validation sample used throughout the case study, and the flagged 200 is the cited recommendation to include at least 100 to 200 individuals in the smallest outcome category, not an analysis sample size.",
    "Recomputed every before-recalibration classification measure from the paper's confusion counts at t=0.1 (414 true positives, 164 false positives, 296 true negatives, 20 false negatives): sensitivity, specificity, predictive values, accuracy, balanced accuracy, Youden index, diagnostic odds ratio, kappa, F1, MCC, net benefit and standardised net benefit all match Table 1 within rounding.",
    "Inferred the after-recalibration confusion counts from Table 1 sensitivity and specificity (427 true positives, 269 false positives, 191 true negatives, 7 false negatives) and recomputed the same classification and net-benefit measures; all match Table 1 within rounding.",
    "Checked prevalence (434/894 = 0.485, reported as 49%), the observed-to-expected components, calibration intercept and slope, discrimination slope and mean absolute prediction error, and the null-model identities linking loglikelihood to McFadden, Cox-Snell and Nagelkerke R-squared and Brier score to scaled Brier; all match within rounding except the logloss cell opened as a ticket.",
    "Checked every Table 1 point estimate against its reported interval and found two anomalies: logloss after recalibration outside its interval, and ECE after recalibration below its interval, the latter examined together with the same-data recalibration fitting opened as a ticket.",
    "Verified that AUROC, AUPRC and pAUROC are identical before and after recalibration, as required for the stated rank-preserving logistic recalibration, and that the text values are correctly rounded versions of Table 1.",
    "Verified the net-benefit arithmetic at t=0.1 before and after recalibration and the standardised net benefit as net benefit divided by prevalence (434/894); both match Table 1.",
    "Checked the expected-cost minimisation, the normalised-versus-unnormalised cost scale in the text and Table 1, and the treat-all and treat-none reference values in Figure 4C against the paper's confusion counts and prevalence; this produced the expected-cost ticket.",
    "Checked that Table 2's recommended core set (AUROC, calibration plot, a clinical-utility measure such as net benefit with a decision curve, and risk-distribution plots) is consistent across the abstract, discussion and conclusion."
  ]
}

out = root/'analysis/pkt_8cdd27f95346_submission.json'
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding='utf-8')
print(out)
print("tickets", len(submission['new_tickets']))
