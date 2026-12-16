import json, subprocess, sys, pathlib

paper = pathlib.Path("parsed/paper.md").read_text()

script1 = """# Values hardcoded from the speech-recognition section and Tables 1 and 5.
# Prose baseline: frame accuracy 58.9% and word error rate 10.9% on the development set.
dev_frame_accuracy = 58.9
dev_wer = 10.9
# Table 1 baseline row, under the heading Test Frame Accuracy.
table1_baseline_frame_accuracy = 58.9
table1_baseline_wer = 10.9
# Table 5 full-data baseline row, also under Test Frame Accuracy.
table5_baseline_test_frame_accuracy = 58.9
# Temperatures tried for distillation; best value used for Table 1 was 2.
temperatures_tried = [1, 2, 5, 10]
best_temperature = 2
# Table 1 frame accuracies, for the internal arithmetic check.
baseline_frame = 58.9
ensemble_frame = 61.1
distilled_frame = 60.8

print(f"dev_frame_equals_table1_test_frame={dev_frame_accuracy == table1_baseline_frame_accuracy}")
print(f"dev_wer_equals_table1_wer={dev_wer == table1_baseline_wer}")
print(f"table5_test_frame_equals_dev_frame={table5_baseline_test_frame_accuracy == dev_frame_accuracy}")
print(f"temperatures_tried={temperatures_tried}")
print(f"temperatures_tried_count={len(temperatures_tried)}")
print(f"best_temperature={best_temperature}")
print(f"frame_transfer_pct={(distilled_frame - baseline_frame) / (ensemble_frame - baseline_frame) * 100:.4f}")
"""

script2 = """import itertools
import math

# Values hardcoded from Table 1 and the Results text.
baseline_frame = 58.9
ensemble_frame = 61.1
distilled_frame = 60.8
baseline_wer = 10.9
ensemble_wer = 10.7
distilled_wer = 10.7
n_words = 23000

frame_transfer_pct = (distilled_frame - baseline_frame) / (ensemble_frame - baseline_frame) * 100
print(f"frame_transfer_pct={frame_transfer_pct:.4f}")

# Rounding corners: each value printed to one decimal is within 0.05 of the printed value.
frame_ratios = []
for b, e, d in itertools.product(
    [baseline_frame - 0.05, baseline_frame + 0.05],
    [ensemble_frame - 0.05, ensemble_frame + 0.05],
    [distilled_frame - 0.05, distilled_frame + 0.05],
):
    frame_ratios.append((d - b) / (e - b) * 100)
print(f"frame_transfer_rounding_corner_min_pct={min(frame_ratios):.4f}")
print(f"frame_transfer_rounding_corner_max_pct={max(frame_ratios):.4f}")

wer_improvement_ensemble_pp = baseline_wer - ensemble_wer
wer_improvement_distilled_pp = baseline_wer - distilled_wer
print(f"wer_improvement_ensemble_pp={wer_improvement_ensemble_pp:.4f}")
print(f"wer_improvement_distilled_pp={wer_improvement_distilled_pp:.4f}")
print(f"wer_improvement_in_words={(baseline_wer - ensemble_wer) / 100 * n_words:.1f}")

se_baseline_pp = math.sqrt(0.109 * (1 - 0.109) / n_words) * 100
se_ensemble_pp = math.sqrt(0.107 * (1 - 0.107) / n_words) * 100
se_diff_independent_pp = math.sqrt(se_baseline_pp**2 + se_ensemble_pp**2)
print(f"se_baseline_wer_pp={se_baseline_pp:.4f}")
print(f"se_ensemble_wer_pp={se_ensemble_pp:.4f}")
print(f"se_diff_independent_scale_pp={se_diff_independent_pp:.4f}")

wer_ratios = []
for b, e, d in itertools.product(
    [baseline_wer - 0.05, baseline_wer + 0.05],
    [ensemble_wer - 0.05, ensemble_wer + 0.05],
    [distilled_wer - 0.05, distilled_wer + 0.05],
):
    wer_ratios.append((b - d) / (b - e) * 100)
print(f"wer_transferred_fraction_rounding_corner_min_pct={min(wer_ratios):.4f}")
print(f"wer_transferred_fraction_rounding_corner_max_pct={max(wer_ratios):.4f}")
print(f"max_true_wer_gap_between_two_10_7_reports_pp={0.1:.4f}")
print(f"max_true_wer_gap_in_words_approx={0.1 / 100 * n_words:.1f}")
"""

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout

out1 = run(script1)
out2 = run(script2)
print("SCRIPT1 STDOUT:\n" + out1)
print("SCRIPT2 STDOUT:\n" + out2)

tickets = [
    {
        "violation_type": "multiple_comparisons",
        "severity": "medium",
        "title": "Speech scores are labelled as both development and test scores, with the chosen temperature reported without saying which set chose it",
        "headline": "The same speech scores are called development scores in one place and test scores in another, leaving unclear whether the chosen settings were picked on the data used for reporting.",
        "impact_tier": "minor",
        "claim_ids": ["C1", "C4"],
        "direction": "weakens",
        "summary": (
            "The baseline speech system is reported at 58.9% frame accuracy and 10.9% word error rate on the development set. "
            "The same baseline numbers then appear in Table 1 under a column headed Test Frame Accuracy, the word error rate is described as being on a 23K-word test set, "
            "and the same 58.9% appears in Table 5 as a test score. It is therefore impossible to tell from the paper whether these figures are development-set figures "
            "(suitable for choosing settings) or test-set figures (which should be reserved for final reporting). This matters because the authors tried four distillation "
            "temperatures (1, 2, 5 and 10), used the best one for Table 1, and do not report the scores at the other temperatures or say which held-out set was used to judge "
            "which was best. If the best temperature was chosen on the same test data shown in Table 1, the distilled model's reported score is the best of four tries on that "
            "test data and is optimistic; if it was chosen on separate development data, the table's Test heading is wrong. The relative arithmetic inside the table is unchanged "
            "either way, so this ticket is about what kind of evidence the numbers are, not about the table's internal comparisons."
        ),
        "anchors": [
            {
                "exact_quote": "training examples. This system achieves a frame accuracy of 58.9%, and a Word Error Rate (WER) of 10.9% on our development set.",
                "location": "Experiments on speech recognition",
                "source_kind": "text"
            },
            {
                "exact_quote": "| System | Test Frame Accuracy | WER |",
                "location": "Table 1",
                "source_kind": "table"
            },
            {
                "exact_quote": "| Baseline | 58.9% | 10.9% |",
                "location": "Table 1",
                "source_kind": "table"
            },
            {
                "exact_quote": "on the ultimate objective of WER (on a 23K-word test set) due to the mismatch in the objective function, but again, the",
                "location": "Experiments on speech recognition / Results",
                "source_kind": "text"
            },
            {
                "exact_quote": "approach. For the distillation we tried temperatures of $[1, {\\bf 2}, 5, 10]$ and used a relative weight of 0.5 on the",
                "location": "Experiments on speech recognition / Results",
                "source_kind": "text"
            },
            {
                "exact_quote": "cross-entropy for the hard targets, where bold font indicates the best value that was used for",
                "location": "Experiments on speech recognition / Results",
                "source_kind": "text"
            },
            {
                "exact_quote": "| System & training set | Train Frame Accuracy | Test Frame Accuracy |",
                "location": "Table 5",
                "source_kind": "table"
            }
        ],
        "math_or_logic_trace": (
            "The baseline numbers are identical in the two labellings: prose development-set frame accuracy 58.9 equals Table 1 Test Frame Accuracy 58.9 and Table 5 Test Frame Accuracy 58.9 for the full-data baseline; "
            "prose development-set word error rate 10.9 equals the Table 1 baseline word error rate 10.9, while the Results text calls the word error rate a 23K-word test-set result. "
            "The paper states that temperatures [1, 2, 5, 10] were tried and that the best value was used for Table 1, but it reports no score for temperatures 1, 5 or 10 and never states which held-out set was used to decide that 2 was best. "
            "A reader therefore cannot distinguish selection on development data followed by test reporting from selection on the reported test data itself. The internal frame-accuracy arithmetic is not in dispute: "
            "(60.8 - 58.9) / (61.1 - 58.9) = 86.36% of the ensemble gain is transferred on the printed numbers, as the verification script shows."
        ),
        "verification_script": script1,
        "verification_stdout": out1,
        "related_flag_ids": []
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "Word-error match rests on single rounded numbers with no variability information",
        "headline": "The word-error result rests on a two-tenths-of-a-point difference on about 23,000 words, with no information about how much results vary between runs.",
        "impact_tier": "major",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": (
            "Table 1 reports word error rates of 10.9% for the single baseline, 10.7% for the ensemble of ten models, and 10.7% for the distilled single model, and the text says the ensemble's "
            "word-error improvement is transferred to the distilled model and calls the word error rate the ultimate objective. On the stated 23K-word test set, the ensemble improvement over the baseline "
            "is 0.2 percentage points, about 46 words, and both the ensemble and distilled model are shown only as the rounded figure 10.7%. The paper gives no individual scores for the ten ensemble members, "
            "even though it says the averaged ensemble significantly outperforms the individual models, and it gives no repeated runs, spread, or paired word-by-word comparison counts from which run-to-run or "
            "test-set variation in these differences could be judged. This ticket is narrow: it does not dispute the frame-accuracy transfer, which is 86.4% on the printed numbers and stays above 80% even at the "
            "rounding extremes. It concerns only the precision of the word-error wording, which is presented as an exact match and a transferred improvement on evidence too coarsely reported to check."
        ),
        "anchors": [
            {
                "exact_quote": "We trained 10 separate models to predict $P(h_t | \\bs_t;\\btheta)$, using exactly the same architecture and training",
                "location": "Experiments on speech recognition / Results",
                "source_kind": "text"
            },
            {
                "exact_quote": "significantly outperform the individual models. We have explored adding diversity to the models by varying the sets of",
                "location": "Experiments on speech recognition / Results",
                "source_kind": "text"
            },
            {
                "exact_quote": "| Baseline | 58.9% | 10.9% |",
                "location": "Table 1",
                "source_kind": "table"
            },
            {
                "exact_quote": "| 10xEnsemble | 61.1% | 10.7% |",
                "location": "Table 1",
                "source_kind": "table"
            },
            {
                "exact_quote": "| Distilled Single model | 60.8% | 10.7% |",
                "location": "Table 1",
                "source_kind": "table"
            },
            {
                "exact_quote": "on the ultimate objective of WER (on a 23K-word test set) due to the mismatch in the objective function, but again, the",
                "location": "Experiments on speech recognition / Results",
                "source_kind": "text"
            },
            {
                "exact_quote": "improvement in WER achieved by the ensemble is transferred to the distilled model.",
                "location": "Experiments on speech recognition / Results",
                "source_kind": "text"
            }
        ],
        "math_or_logic_trace": (
            "Printed word error rates: baseline 10.9%, ensemble 10.7%, distilled 10.7%. The ensemble improvement is 10.9 - 10.7 = 0.2 percentage points, which is 0.002 x 23000 = 46 words on the stated 23K-word test set. "
            "As a scale check only, the simple binomial standard error for a single rate near 10.8% on 23000 words is about 0.20-0.21 percentage points, and combining the baseline and ensemble scales independently gives about 0.29 percentage points, "
            "larger than the 0.2-point difference. A proper paired comparison on the same test set could be more precise, but it would need the discordant word counts, which are not reported, so no significance conclusion can be reconstructed either way. "
            "Rounding adds a further limit: two systems both printed as 10.7% can have true rates differing by up to just under 0.10 percentage points (about 23 words), and across the rounding corners the fraction of the ensemble word-error improvement "
            "apparently transferred ranges from 50% to 200%, even though it is 100% on the printed point values. By contrast, the frame-accuracy transfer is 86.36% on the printed values and its rounding-corner range is about 81.8% to 90.9%, so the "
            "more-than-80% frame-accuracy claim survives rounding; the flaw is confined to the word-error precision and to the word significantly, for which no individual-model scores or variability measures are given."
        ),
        "verification_script": script2,
        "verification_stdout": out2,
        "related_flag_ids": []
    }
]

for t in tickets:
    for a in t["anchors"]:
        assert a["exact_quote"] in paper, f"ANCHOR NOT FOUND: {a['exact_quote']!r}"

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the Table 1 frame-accuracy transfer: (60.8 - 58.9) / (61.1 - 58.9) = 86.36% on the printed values, and 81.8% to 90.9% across the one-decimal rounding corners, so the more-than-80% frame-accuracy claim in C1 survives rounding of the published numbers.",
        "Recomputed the Table 1 word-error differences: baseline 10.9% to ensemble 10.7% and to distilled 10.7% is 0.2 percentage points (about 46 words on the stated 23K-word test set); the independent binomial scale for the difference is about 0.29 percentage points, a paired comparison cannot be reconstructed without discordant counts, and rounding alone allows the two 10.7% figures to differ by up to just under 0.10 percentage points.",
        "Checked the evaluation-set labelling for Tables 1 and 5: the identical baseline figures 58.9% and 10.9% are described in prose as development-set results and in the tables and Results text as test-set results, and the speech section states that four temperatures were tried with the best used for Table 1 without reporting the other temperatures' scores or naming the set used to choose among them.",
        "Recomputed the Table 5 soft-target arithmetic in C4: (57.0 - 44.5) / (58.9 - 44.5) = 86.8% of the gap between the 3%-data hard-target baseline and the full-data baseline is recovered, the remaining gap is 1.9 percentage points (consistent with about 2% shy read as percentage points), and 3% of the stated about 700M training examples is about 21M (consistent with about 20M).",
        "Verified that the paper discloses that the soft targets in the 3% experiment come from a model trained on all of the data, so the 3% figure describes the student's training examples rather than undisclosed extra data; no ticket was opened on that point.",
        "Recomputed the stated model size from the stated architecture: a 26 x 40 = 1040 input, eight layers of 2560 units, and a 14000-unit output layer give 84,412,080 parameters, consistent with about 85M as stated.",
        "Triaged the in-scope deterministic percentage-sum flags for Tables 1 and 5 (column sums 180.8%, 32.3%, 196.1% and 160.4%): each column is a per-system accuracy or word-error rate for alternative systems, not a set of shares that should sum to 100%, so those flags are false positives and no ticket was opened for them.",
        "Read the full Experiments on speech recognition, Results and Soft Targets as Regularizers sections and confirmed they contain no individual ensemble-member scores, no repeated-run results or spread, and no paired comparison counts behind the word-error and significantly wording."
    ]
}

out_path = pathlib.Path("analysis/pkt_d180cb58b647_submission.json")
out_path.write_text(json.dumps(submission, indent=2) + "\n")
print(f"WROTE {out_path}")
