import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_7c05efe0ffc7/data/papers/arxiv_2109_13410_f9c771ea6a")
PY = "/home/epsilon/Desktop/auto-peer-review/.venv/bin/python"
paper = (ROOT / "parsed/paper.md").read_text()

def anchor(quote, location, kind):
    assert quote in paper, f"QUOTE NOT FOUND: {quote[:120]!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": None}

def script_and_stdout(fname):
    p = ROOT / "analysis" / fname
    code = p.read_text()
    assert "open(" not in code and "read_text" not in code and "paper.md" not in code and "parsed/" not in code
    out = subprocess.run([PY, str(p)], capture_output=True, text=True, check=True).stdout
    return code, out.rstrip("\n")

s1, o1 = script_and_stdout("verify_ticket1_ablation_mismatch.py")
s2, o2 = script_and_stdout("verify_ticket2_pw_hurts.py")
s3, o3 = script_and_stdout("verify_ticket3_dynamic_baselines.py")
s4, o4 = script_and_stdout("verify_ticket4_calibration.py")

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "medium",
        "title": "Main-text and appendix ablation tables report different scores for the same static-object experiments",
        "headline": "The same ablation experiment is reported with two different sets of scores in the main text and the appendix.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "The main-text ablation table ('Semantic Instance Segmentation Transfer Ablation') and the appendix per-class "
            "ablation table ('Ablation Study on Semantic Segmentation of Static Objects') purport to describe the same "
            "experiment on the same 120 static-object images, yet every intermediate semantic row differs: LA is 67.6 "
            "in the main text but 68.7 in the appendix, LA+PW+CO is 76.8 versus 79.2, and LA+PW+CO+3D is 78.2 versus "
            "80.8 (accuracy differs too, e.g. LA+PW+CO+3D 92.4 versus 93.0). Only the Full Model row agrees (81.2/93.1). "
            "The appendix values are the exact means of their own 14 per-class scores, so the main-text intermediate "
            "rows cannot be reconciled with the appendix data. Readers therefore cannot tell which component gains the "
            "paper actually measured, even though the ranking of rows and the Full Model headline result are unchanged."
        ),
        "anchors": [
            anchor(r"{\small LA } | 67.6 | 88.7 | 72.3 | 86.7 \tabularnewline",
                   "Main-text ablation table 'Semantic Instance Segmentation Transfer Ablation', LA row, semantic columns", "table"),
            anchor(r"{\small LA } | 95.4 | 34.0 | 48.5 | 66.6 | 88.4 | 82.8 | 91.8 | 54.2 | 88.9 | 61.7 | 53.8 | 52.0 | 53.6 | 89.6 | 68.7 | 89.1 \tabularnewline",
                   "Appendix ablation table 'Ablation Study on Semantic Segmentation of Static Objects', LA row: 14 per-class scores then mIoU 68.7, Acc 89.1", "table"),
            anchor(r"{\small LA+PW+CO+3D } | 78.2 | 92.4 | 83.6 | 91.7\tabularnewline",
                   "Main-text ablation table, LA+PW+CO+3D row, semantic columns", "table"),
            anchor(r"{\small LA+PW+CO+3D } | 95.1 | 72.7 | 84.0 | 67.3 | 90.3 | 84.1 | 92.2 | 93.1 | 90.8 | 77.3 | 63.0 | 72.1 | 56.7 | 92.8 | 80.8 | 93.0 \tabularnewline",
                   "Appendix ablation table, LA+PW+CO+3D row: 14 per-class scores then mIoU 80.8, Acc 93.0", "table"),
        ],
        "math_or_logic_trace": (
            "For each ablation row, average the appendix's 14 per-class IoU scores: LA gives 68.66 (reported 68.7), "
            "LA+3D 71.65 (71.7), LA+PW 67.54 (67.5), LA+PW+CO 79.21 (79.2), LA+PW+CO+3D 80.82 (80.8), Full Model 81.23 "
            "(81.2) - the appendix is internally consistent to rounding. The main-text semantic mIoU for the identical "
            "row labels is lower in every intermediate case (67.6, 70.4, 66.6, 76.8, 78.2), a gap of 0.9 to 2.6 points, "
            "with matching accuracy gaps of 0.3 to 0.7 points. The Full Model row (81.2/93.1) and all instance and "
            "confidence-filtered rows agree across the two tables, so this is not a wholesale definition difference; "
            "the intermediate semantic rows in one of the two tables are simply different numbers for the same runs."
        ),
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Paper claims every model component increases performance, but the pairwise pixel term alone decreases it",
        "headline": "One model component actually makes the results worse on its own, despite the text saying every component helps.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "In the ablation text the authors state that each component is able to increase performance. Their own "
            "numbers contradict this for the pixel pairwise term (PW): adding PW alone to the appearance-only model "
            "(LA) lowers semantic mIoU from 67.6 to 66.6 and accuracy from 88.7 to 87.9 in the main-text table, and "
            "from 68.7 to 67.5 mIoU and 89.1 to 88.2 accuracy in the appendix table. Instance accuracy also falls "
            "(86.7 to 85.8). PW only appears beneficial once the 3D primitive constraints are also present, and the "
            "design contains no row isolating PW in that combined setting, so the blanket 'each component increases "
            "performance' statement is not supported as written. The Full Model remains the best row, so the main "
            "transfer result is unaffected; only the component-by-component attribution is overstated."
        ),
        "anchors": [
            anchor("We note that each component is able to increase performance.",
                   "Label Transfer Evaluation, Ablation Study paragraph", "text"),
            anchor(r"we incrementally add the terms $\varphi^{\cL}$,$\psi^{\cP, \cL}$ related to the 3D points (``3D''), the semantic pairwise term $\psi^{\cP,\cP}$ between pixels (``PW'')",
                   "Label Transfer Evaluation, Ablation Study paragraph describing the component chain", "text"),
            anchor(r"{\small LA+PW } | 66.6 | 87.9 | 72.9 | 85.8\tabularnewline",
                   "Main-text ablation table, LA+PW row (semantic mIoU 66.6, Acc 87.9, below the LA row's 67.6/88.7)", "table"),
        ],
        "math_or_logic_trace": (
            "Main-text semantic scores: LA (mIoU 67.6, Acc 88.7) minus LA+PW (66.6, 87.9) gives deltas of -1.0 mIoU "
            "and -0.8 accuracy when PW is the only addition. Appendix semantic scores give the same direction: LA "
            "68.7/89.1 to LA+PW 67.5/88.2, deltas -1.2 and -0.9. Instance accuracy likewise drops 86.7 to 85.8. "
            "Whichever of the two conflicting tables is correct (see companion ticket), adding PW alone hurts, which "
            "directly contradicts the sentence claiming each component increases performance. The large gain in the "
            "table comes at the LA+PW to LA+PW+CO step (+10.2 main-text / +11.7 appendix mIoU), i.e. when the primitive "
            "constraints are added together with PW, not from PW by itself."
        ),
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Dynamic-object evaluation omits all 3D-to-2D baselines, so superiority there rests only on weak 2D baselines",
        "headline": "On moving objects, the method is only compared with older 2D methods, not with the strongest 3D methods used for stationary scenes.",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "For stationary scenes the paper compares against 3D-to-2D baselines (projected primitives, mesh and "
            "points plus graph cuts), and the best of those reaches 72.6 mIoU on static objects. For moving objects, "
            "however, every one of those 3D baselines is left unevaluated (shown as '--'), as are the fully connected "
            "CRF and PSPNet, leaving only three 2D-to-2D propagation baselines, the best of which scores just 37.2 "
            "mIoU against the proposed method's 63.5. The text explains the omission only for the two semantic-only "
            "methods; the dynamic per-class table caption even promises a 3D-to-2D (bottom) section that does not "
            "appear. The paper's carefully scoped sentence - outperforming all 2D label transfer baselines on dynamic "
            "objects - is supported, but any broader reading that the method beats the 3D-to-2D competitors on "
            "dynamic objects as well is not demonstrated, because those competitors were never run there even though "
            "dynamic 3D primitives are available to the proposed method itself."
        ),
        "anchors": [
            anchor("We evaluate our method on dynamic objects against 2D label transfer baselines. Here, we consider all static regions as a single background class during evaluation.",
                   "Label Transfer Evaluation, Dynamic Objects paragraph", "text"),
            anchor("We compare our method to 2D label transfer baselines (top) and to 3D to 2D label transfer baselines (bottom) on $120$ consecutive images that contain dynamic objects.",
                   "Caption of the per-class dynamic-object results table (appendix), which lists no 3D-to-2D rows", "table"),
            anchor(r"{\small 3D Points + GC } | 3D | 72.6 | 87.8 | -- | --\tabularnewline",
                   "Main-text baseline comparison table, 3D Points + GC row: static mIoU 72.6 with '--' in both dynamic columns", "table"),
        ],
        "math_or_logic_trace": (
            "Label-source column of the baseline table: the three 3D-to-2D baselines are 3D Primitives + GC (static "
            "mIoU 49.4), 3D Mesh + GC (66.8) and 3D Points + GC (72.6); all three show '--' for dynamic mIoU and "
            "accuracy. The only baselines with dynamic numbers are Label Prop. (37.2), Sparse Track. + GC (8.2) and "
            "3D Prop. + GC (14.5), so the best evaluated dynamic baseline trails the proposed method (63.5) by 26.3 "
            "points - a comparison against the weakest field, while the strongest static competitor (72.6 static "
            "mIoU, only 8.6 behind the proposed 81.2) has no dynamic result at all. Hence dynamic superiority over "
            "3D-to-2D methods is asserted by the table layout/caption but never measured."
        ),
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Higher scores after discarding the least confident 30% of pixels show ranking, not calibration",
        "headline": "Showing that keeping the easiest 70% of pixels scores higher does not prove the confidence scores are well calibrated.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "The paper argues its uncertainty estimates are well calibrated because keeping only the 70% most "
            "confident pixels raises semantic mIoU from 81.2 to 94.3 and accuracy from 93.1 to 98.4. That experiment "
            "only shows the entropy ranking separates easier pixels from harder ones: the implied accuracy on the "
            "discarded 30% is about 80.7%, well below the kept pixels' 98.4%. Calibration is a stronger property - "
            "predicted confidence matching empirical accuracy within confidence levels - and no such comparison (no "
            "reliability bins, no expected-versus-observed accuracy) is reported anywhere. The numbers are also not "
            "comparable at face value, because the 70% figures are computed on a reduced, easier pixel subset. The "
            "entropy score may still be useful for ranking and for the confidence weighting used later, but the "
            "'well calibrated' conclusion is not demonstrated by the evidence given."
        ),
        "anchors": [
            anchor("Sorting all pixels according to their entropy allows us to predict the most certain regions in the image.",
                   "Label Transfer Evaluation, Label Uncertainty paragraph", "text"),
            anchor("Note how this helps to boost our performance to $94.3%$ mIoU and $98.4%$ accuracy when predicting at $70%$ pixel density, demonstrating that our uncertainty estimates are well calibrated.",
                   "Label Transfer Evaluation, Label Uncertainty paragraph", "text"),
        ],
        "math_or_logic_trace": (
            "Overall accuracy is a coverage-weighted average of kept-pixel and dropped-pixel accuracy. At full "
            "coverage accuracy is 93.1; at 70% coverage the kept pixels score 98.4. Solving "
            "93.1 = 0.70*98.4 + 0.30*x gives x = 80.7% for the dropped pixels. So the experiment demonstrates that "
            "high-entropy (dropped) pixels are less accurate than low-entropy (kept) pixels - a ranking/discrimination "
            "property that holds for any monotone rescaling of the confidence score, calibrated or not. Calibration "
            "would require, for pixels grouped by predicted confidence, that mean predicted confidence equals the "
            "fraction correct in each group; neither predicted-confidence values nor bin-wise accuracies are reported, "
            "and entropy alone (a spread measure over class probabilities, not itself a probability of correctness) "
            "cannot establish it. The claim therefore overstates what the 70%-density numbers prove."
        ),
        "verification_script": s4,
        "verification_stdout": o4,
        "related_flag_ids": [],
    },
]

checks = [
    "Recomputed the mean-IoU (average of per-class IoU) for every row of the per-class static baseline table (14 classes), the per-class dynamic baseline table (7 classes), and the appendix per-class semantic and instance ablation tables (14 and 5 classes): all matched the reported mIoU within 0.06 points (rounding), so those tables are internally consistent.",
    "Cross-checked the summary baseline table against the per-class static and dynamic tables, and the main-text ablation table's Full Model and confidence-filtered rows against the appendix tables: all agree, except the intermediate semantic ablation rows documented in the first ticket.",
    "Checked every ablation step claim in the text against both versions of the ablation numbers, finding the pairwise-term-alone decrease documented in the second ticket.",
    "Verified annotation-time arithmetic: 3 hours x 60 / 240 frames = 0.75 minutes per image, and the 2D comparison (20 labelled images x 60 minutes = 20 hours per 200-frame batch) is arithmetically correct; the 0.75-minute figure counts 3D annotator placement time for a whole batch shared across frames, and even amortising the 125-image manual training set over the full release would not overturn the direction of the comparison, so no ticket was opened there.",
    "Verified sample counts and scopes: 125 manual training images; 240 evaluation frames split as 120 static (5 suburbs, 14 classes) plus 120 dynamic (8 suburbs, 7 classes), matching the 13 suburbs stated in the text.",
    "Checked dynamic-object baseline coverage in the summary and per-class dynamic tables (documented in the third ticket) and re-read the dynamic-object text, which scopes its claim to 2D baselines.",
    "Checked the confidence-filtered rows (90/80/70%) for arithmetic consistency with the Full Model row via the coverage-weighted accuracy decomposition (documented in the fourth ticket).",
    "Reviewed the label-transfer model equations (unary, pairwise and learning objective) for sign or derivation errors; learned weights can absorb the differing sign conventions, so no derivation flaw was confirmed.",
    "Triaged the deterministic forensics report (statcheck, GRIM, table-math, sample-drift and related checks: zero flags); the table inconsistencies found here are cross-table contradictions that those single-table checks do not catch.",
    "No replication code or data were present in the workspace, so all checks were performed by recomputation from the numbers printed in the paper itself.",
]

submission = {"new_tickets": tickets, "checks_performed": checks}
out = ROOT / "analysis/pkt_df260de17a39_submission.json"
out.write_text(json.dumps(submission, indent=2))
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    assert t["headline"] and t["impact_tier"] in ("critical", "major", "minor")
    assert "pkt_" not in t["headline"] and "pkt_" not in t["summary"]
    assert "table_" not in t["summary"].lower().replace("table ", "table")
print("builder sanity checks passed")
