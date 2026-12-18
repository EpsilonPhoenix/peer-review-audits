import json, subprocess, sys, pathlib

script_a = '''# Standalone check of the Random Guess rows in Table 30 (LAM) and Table 31 (TTM).
# Numbers hardcoded from the paper tables:
# Table 30 Random Guess: val Acc 8.57, mAP 51.19; test Acc 7.98, mAP 50.96.
# Table 31 Random Guess: val Acc 32.44, mAP 53.82; test Acc 47.41, mAP 50.16.
# Paper text for LAM: the random-guess model always predicts looking-at-me and
# 92% of test cases are negative, so its Acc equals the positive prevalence.
lam = {"val": (8.57, 51.19), "test": (7.98, 50.96)}
ttm = {"val": (32.44, 53.82), "test": (47.41, 50.16)}
print("LAM: always-positive Acc = positive prevalence; random ranking AP(positive) = prevalence")
for split, (acc, reported_map) in lam.items():
    prevalence = acc
    expected_positive_ap = prevalence
    macro_ap = (prevalence + (100.0 - prevalence)) / 2.0
    print(f"LAM {split}: prevalence={prevalence:.2f}% expected_random_positive_AP={expected_positive_ap:.2f}% reported_mAP={reported_map:.2f}% discrepancy={reported_map - expected_positive_ap:.2f}pp macro_of_both_classes={macro_ap:.2f}%")
print("TTM under the same always-positive reading of the Random Guess row:")
for split, (acc, reported_map) in ttm.items():
    prevalence = acc
    expected_positive_ap = prevalence
    macro_ap = (prevalence + (100.0 - prevalence)) / 2.0
    print(f"TTM {split}: prevalence={prevalence:.2f}% expected_random_positive_AP={expected_positive_ap:.2f}% reported_mAP={reported_map:.2f}% discrepancy={reported_map - expected_positive_ap:.2f}pp macro_of_both_classes={macro_ap:.2f}%")
print("Conclusion: reported random mAP near 50% cannot be positive-class AP for an always-positive chance model; it matches an undisclosed average over both classes, and a constant model would give exactly 50.00%.")
'''

script_b = '''# Standalone check: trivial always-negative (majority) accuracy vs reported baselines.
# Hardcoded Table 30 (LAM): Random Guess Acc val 8.57, test 7.98 (always-positive per paper text,
# so negatives = 100 - positive prevalence). Baseline (Gaze360) Acc val 91.78, test 87.97.
# Baseline (Random) Acc val 86.45, test 75.38.
# Hardcoded Table 31 (TTM): Random Guess Acc val 32.44, test 47.41; Baseline Acc val 64.31, test 49.75.
lam_random_acc = {"val": 8.57, "test": 7.98}
lam_gaze360_acc = {"val": 91.78, "test": 87.97}
lam_randominit_acc = {"val": 86.45, "test": 75.38}
print("LAM Table 30: always-negative majority Acc = 100 - always-positive Acc")
for split in ["val", "test"]:
    majority_acc = 100.0 - lam_random_acc[split]
    print(f"LAM {split}: majority_always_negative={majority_acc:.2f}% Gaze360={lam_gaze360_acc[split]:.2f}% Gaze360_minus_majority={lam_gaze360_acc[split] - majority_acc:+.2f}pp RandomInit={lam_randominit_acc[split]:.2f}% RandomInit_minus_majority={lam_randominit_acc[split] - majority_acc:+.2f}pp")
ttm_random_acc = {"val": 32.44, "test": 47.41}
ttm_baseline_acc = {"val": 64.31, "test": 49.75}
print("TTM Table 31 under the same always-positive convention for the Random Guess row:")
for split in ["val", "test"]:
    majority_acc = 100.0 - ttm_random_acc[split]
    print(f"TTM {split}: implied_majority_always_negative={majority_acc:.2f}% Baseline={ttm_baseline_acc[split]:.2f}% Baseline_minus_majority={ttm_baseline_acc[split] - majority_acc:+.2f}pp")
print("Conclusion: on LAM test both baselines score below the trivial always-negative rule; on LAM val only Gaze360 is above it, by 0.35pp.")
'''

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout

out_a = run(script_a)
out_b = run(script_b)
print("---A---\n"+out_a+"---B---\n"+out_b)

PAPER = "parsed/paper.md"

def anchor(q, loc, kind):
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": PAPER}

tickets = [
    {
        "violation_type": "impossible_statistic",
        "severity": "high",
        "title": "Random-guess mAP in Tables 30-31 is incompatible with the stated always-positive chance model",
        "headline": "The chance scores in Tables 30 and 31 mix two different guessing rules",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "In Table 30 the paper explains the random-guess accuracy of about 8% by saying the model always predicts looking-at-me and 92% of test cases are negative, so only about 8% of cases are positive. With about 8% positives, a purely random ranking should score about 8% average precision for the looking-at-me class, not the reported 50.96%. The reported value near 50% matches averaging the positive-class score with the negative-class score, but the paper never states that averaging, and a constant always-positive model would give exactly 50% under that averaging rather than 51.19% / 50.96%. The same pattern appears for talking-to-me on validation (32.44% accuracy but 53.82% mAP). Readers therefore cannot tell whether the baseline mAP values of 78.07% and 55.06% are positive-class scores or averages over both classes, which matters greatly when one class is 92% of the data.",
        "anchors": [
            anchor("The random guess model achieves about 8% accuracy because the negative samples account for 92% of the test split and the model always predicts looking at me.", "Appendix: Social Interaction Benchmark, LAM results paragraph following Table 30", "text"),
            anchor("| Random Guess | 8.57 | 51.19 | 7.98 | 50.96 |", "Table 30 (Results of LAM), Random Guess row", "table"),
            anchor("| Random Guess | 32.44 | 53.82 | 47.41 | 50.16 |", "Table 31 (Results of TTM), Random Guess row", "table"),
            anchor("We use mean average precision (mAP) and Top-1 accuracy to quantify the classification performance for both tasks. Unlike AVD, we measure precision at every frame.", "Ego4D Benchmark Suite - Social Interactions, Evaluation metrics and baselines", "text"),
        ],
        "math_or_logic_trace": "LAM test: paper states negatives are 92% and the chance model always predicts the positive label, so positive prevalence p = 100-92.02 = 7.98% (exactly the Table 30 test Acc). For random ranking scores, expected average precision for the positive class equals prevalence, 7.98%, but Table 30 reports random mAP 50.96%, a 42.98pp discrepancy (val: 51.19-8.57=42.62pp). Averaging positive- and negative-class AP gives (7.98+92.02)/2 = 50.00% regardless of prevalence, matching the near-50% reported values, but that macro-averaging is never stated for the binary label y; moreover a constant-score always-positive model would yield macro AP exactly 50.00%, not 50.96%/51.19%, so the Acc and mAP in the same row cannot come from the single chance model described. TTM val shows the same gap under the same always-positive reading: 53.82-32.44=21.38pp. Baseline mAPs (78.07% LAM, 55.06% TTM) are therefore not interpretable as positive-class AP as a reader would assume.",
        "verification_script": script_a,
        "verification_stdout": out_a,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "high",
        "title": "LAM accuracy in Table 30 loses to the always-negative majority rule on the test split",
        "headline": "A trivial never-says-yes rule beats the reported models on accuracy",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "Table 30 compares the models only with an always-looks-at-me chance rule that scores 7.98% on test. Because the paper states 92% of test cases are negative, the opposite trivial rule - always predicting not-looking-at-me - scores 92.02% on test, above both baseline accuracies of 87.97% (initialised from Gaze360) and 75.38% (randomly initialised). On validation the same majority rule scores 91.43%, only 0.35 points below the best baseline and above the randomly initialised baseline. The accuracy column therefore looks like a large gain over chance only because the weaker trivial rule was chosen; accuracy alone does not show the baselines beat a constant predictor, even though their ranking scores are above chance. Under the same always-positive reading, the Table 31 talking-to-me baseline also falls below the implied majority rule on both splits.",
        "anchors": [
            anchor("The random guess model achieves about 8% accuracy because the negative samples account for 92% of the test split and the model always predicts looking at me.", "Appendix: Social Interaction Benchmark, LAM results paragraph following Table 30", "text"),
            anchor("| Baseline (Gaze360) | 91.78 | 79.90 | 87.97 | 78.07 |", "Table 30 (Results of LAM), Baseline (Gaze360) row", "table"),
            anchor("| Baseline (Random) | 86.45 | 72.11 | 75.38 | 66.07 |", "Table 30 (Results of LAM), Baseline (Random) row", "table"),
            anchor("| Baseline | 64.31 | 56.50 | 49.75 | 55.06 |", "Table 31 (Results of TTM), Baseline row", "table"),
        ],
        "math_or_logic_trace": "LAM test: always-positive Acc 7.98% implies negatives = 100-7.98 = 92.02%, so always-negative Acc = 92.02%. Differences: Gaze360 87.97-92.02 = -4.05pp; random-init 75.38-92.02 = -16.64pp. LAM val: majority = 100-8.57 = 91.43%; Gaze360 minus majority = 91.78-91.43 = +0.35pp; random-init minus majority = 86.45-91.43 = -4.98pp. TTM (same always-positive convention): val majority 67.56% vs baseline 64.31% (-3.25pp); test majority 52.59% vs baseline 49.75% (-2.84pp). Hence the reported Acc gains over the chosen always-positive comparator reverse against the opposite constant predictor.",
        "verification_script": script_b,
        "verification_stdout": out_b,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "TTM task is defined frame-level but the baseline is described segment-level with no stated conversion",
        "headline": "The talking-to-me baseline is described per utterance, not per frame as defined",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "The appendix defines both tasks as frame-level predictions and the main text says precision is measured at every frame. The talking-to-me baseline, however, is described as producing one result for each audio segment of up to 1.5 seconds, and segments shorter than 0.15 seconds are skipped in training. The paper does not state how a single segment result is turned into frame-by-frame predictions, or whether short segments are also skipped, broadcast, or scored differently at validation and test time. Table 31 therefore cannot be reproduced unambiguously as the frame-level task defined in the paper.",
        "anchors": [
            anchor("The LAM and TTM tasks are defined as a frame-level prediction $y$, which stands in contrast to audio analysis tasks where labels are often assigned at the level of audio frames or segments.", "Appendix: Social Interaction Benchmark, Formal Task Definition", "text"),
            anchor("each audio segment is paired with an associated face crop. Since the audio segments vary substantially in duration, we break the long utterances into short segments whose maximum duration is limited to 1.5s. If the segment is shorter than 0.15s, we skip it in the training stage.", "Appendix: Social Interaction Benchmark, TTM baseline paragraph", "text"),
            anchor("to get the TTM result for the visible faces associated with the segment", "Appendix: Social Interaction Benchmark, TTM baseline paragraph", "text"),
        ],
        "math_or_logic_trace": "Formal definition: output is a binary label y per centre frame t. Baseline description: input/output unit is an audio segment (maximum 1.5s, segments <0.15s skipped in training) paired with a face crop, yielding one TTM result per segment-face pair. No mapping from segment-level outputs to the frame-level evaluation stated in the main text ('measure precision at every frame') is given, and the <0.15s skip is stated only for training. The evaluated sample unit for Table 31 is therefore ambiguous: segment, segment-face pair, or broadcast-to-frames each give different weighting (a 1.5s segment contributes 10x the frames of a 0.15s segment).",
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": "Outside the tickets above, the Social split arithmetic (389+50+133=572 clips; 32.4+4.2+11.1=47.7 hours; about 5 minutes per clip) matches Table 3, and the LAM/TTM mAP values quoted in the text (66.07%, 78.07%, 55.06%) match Tables 30-31; the stated 9.77% TTM mAP increase is the correct relative increase over 50.16 (4.90 percentage points). No other substantive Social Interactions flaws were confirmed.",
    "checks_performed": [
        "Verified Social split totals from the Annotation Statistics paragraph: 389+50+133=572 clips and 32.4+4.2+11.1=47.7 hours, with per-split average clip lengths of about 5.0 minutes, matching the Table 3 Social row (47.7 hours, 572 clips, 5 min).",
        "Cross-checked text-quoted LAM test mAPs (66.07% random-init, 78.07% Gaze360) and the Discussion values (78.07 LAM, 55.06 TTM) against Tables 30-31; all match.",
        "Recomputed the TTM relative mAP increase: (55.06-50.16)/50.16 = 9.77% (4.90 percentage points), so that percentage is a correct relative figure and was not ticketed.",
        "Recomputed random-guess prevalence, expected positive-class AP under random ranking, both-class macro AP, and always-negative majority accuracies for Tables 30-31 with standalone hardcoded scripts (Tickets 1-2).",
        "Audited LAM/TTM formal definitions against the baseline descriptions, including frame-level versus audio-segment-level units and the shorter-than-0.15s training skip (Ticket 3).",
        "Checked deterministic forensics flags for this scope: forensics.json contains 0 flags, and no additional Social-table arithmetic errors beyond the tickets above were confirmed.",
    ],
}

out_path = pathlib.Path("/tmp/apr-swarm-work/paper_2f4103440335/data/papers/arxiv_2110_07058_bb4799679d/analysis/pkt_55b204f941a8_submission.json")
out_path.write_text(json.dumps(submission, indent=2))
print("wrote", out_path)
