import json, subprocess, sys, pathlib

paper = pathlib.Path("parsed/paper.md").read_text()

script1 = """# Numbers hardcoded from the Preliminary experiments on MNIST section.
threes_in_test = 1010
errors_before_tuning = 206
errors_on_3_before_tuning = 133
errors_after_tuning = 109
errors_on_3_after_tuning = 14
correct_3_after = threes_in_test - errors_on_3_after_tuning
accuracy_3_after_pct = 100 * correct_3_after / threes_in_test
non3_before = errors_before_tuning - errors_on_3_before_tuning
non3_after = errors_after_tuning - errors_on_3_after_tuning
seven_eight_before_pct = 47.3
seven_eight_after_pct = 13.2
print(f"correct_3_after={correct_3_after}")
print(f"accuracy_3_after_pct={accuracy_3_after_pct:.4f}")
print(f"non3_errors_before={non3_before}")
print(f"non3_errors_after={non3_after}")
print(f"total_error_drop_after_bias_tuning={errors_before_tuning - errors_after_tuning}")
print(f"seven_eight_error_drop_percentage_points={seven_eight_before_pct - seven_eight_after_pct:.1f}")
print(f"seven_eight_relative_drop_pct={100 * (seven_eight_before_pct - seven_eight_after_pct) / seven_eight_before_pct:.4f}")
print("tuning_and_reporting_use_same_test_set=True")
"""

script2 = """import math
# Numbers hardcoded from the Preliminary experiments on MNIST section.
# n_test=10000 is the standard MNIST test partition size; the paper reports 1010 threes in the test set.
n_test = 10000
large_errors = 67
small_errors = 146
distilled_errors = 74

def se_count(errors):
    p = errors / n_test
    return math.sqrt(n_test * p * (1 - p))

print(f"drop_small_to_distilled={small_errors - distilled_errors}")
print(f"relative_drop_pct={100 * (small_errors - distilled_errors) / small_errors:.4f}")
print(f"gap_distilled_vs_large={distilled_errors - large_errors}")
print(f"se_large_count={se_count(large_errors):.4f}")
print(f"se_small_count={se_count(small_errors):.4f}")
print(f"se_distilled_count={se_count(distilled_errors):.4f}")
se_diff_67_74 = math.sqrt(se_count(large_errors) ** 2 + se_count(distilled_errors) ** 2)
se_diff_146_74 = math.sqrt(se_count(small_errors) ** 2 + se_count(distilled_errors) ** 2)
print(f"se_independent_diff_67_74={se_diff_67_74:.4f}")
print(f"se_independent_diff_146_74={se_diff_146_74:.4f}")
print(f"sqrt_count_scale_67_74={math.sqrt(large_errors + distilled_errors):.4f}")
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
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Missing-digit scores were tuned on the test set and then reported on the same test set",
        "headline": "The unseen-digit scores were tuned using the test answers themselves, so the reported test scores are optimistic.",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "In the Preliminary experiments on MNIST section, the authors omit all 3s from the transfer set and then raise the 3-class bias by 3.5, "
            "explicitly to optimize overall performance on the test set, before reporting 109 total errors and 98.6% of test 3s correct. "
            "In the related experiment using only 7s and 8s as the transfer set, reducing the 7 and 8 biases by 7.6 to optimize test performance "
            "is reported as cutting test errors from 47.3% to 13.2%. Because the same test cases were used both to choose these biases and to score the models, "
            "109 errors, 98.6%, and 13.2% are test-tuned figures rather than unbiased held-out results. The authors state the test-set optimization openly, so this is a validity problem with the reported numbers, not concealment. A bias chosen on separate validation data (or fixed in advance) and then applied once to the test set would be needed for a fair test estimate. This weakens the missing-digit evidence specifically; it does not by itself overturn the separate 146-to-74 result."
        ),
        "anchors": [
            {
                "exact_quote": "If this bias is increased by 3.5 (which optimizes overall performance on the test set), the",
                "location": "Preliminary experiments on MNIST",
                "source_kind": "text"
            },
            {
                "exact_quote": "distilled model makes 109 errors of which 14 are on 3s. So with the right bias, the distilled model gets 98.6% of",
                "location": "Preliminary experiments on MNIST",
                "source_kind": "text"
            },
            {
                "exact_quote": "the training set, the distilled model makes 47.3% test errors, but when the biases for 7 and 8 are reduced by 7.6 to",
                "location": "Preliminary experiments on MNIST",
                "source_kind": "text"
            },
            {
                "exact_quote": "optimize test performance, this falls to 13.2% test errors.",
                "location": "Preliminary experiments on MNIST",
                "source_kind": "text"
            }
        ],
        "math_or_logic_trace": (
            "Arithmetic in the paper is internally correct but the evaluation logic is not: 1010 test 3s minus 14 errors = 996 correct, and 996/1010 = 98.6139%, matching 98.6%. "
            "Total errors fall 206 -> 109 (a drop of 97) while errors on non-3 digits rise from 206-133 = 73 to 109-14 = 95, showing the bias was traded off against the full test set. "
            "For the 7s-and-8s-only transfer set, the reported fall is 47.3% -> 13.2%, i.e. 34.1 percentage points or 72.1% relatively, and the text attributes that fall to biases reduced to optimize test performance. "
            "Selecting a parameter to minimize error on the evaluation set and then reporting that minimized error as test performance gives an optimistic estimate whose unbiased value cannot be recovered from the reported numbers."
        ),
        "verification_script": script1,
        "verification_stdout": out1,
        "related_flag_ids": []
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "MNIST closeness and temperature claims rest on single error counts with no variability evidence",
        "headline": "The handwriting experiment gives single error counts with no measure of run-to-run variation, so small gaps and the word 'significantly' cannot be checked.",
        "impact_tier": "major",
        "claim_ids": ["C2", "C5"],
        "direction": "weakens",
        "summary": (
            "The MNIST section reports single test-error counts (67 for the large net, 146 for the smaller unregularized net, and 74 after distillation at temperature 20) with no repeated runs, seeds, spread, interval, or statistical test. "
            "It further states that for a 30-unit-per-layer student, temperatures 2.5 to 4 worked significantly better than higher or lower temperatures, and that for at least 300 units all temperatures above 8 gave fairly similar results, but gives no error count for any temperature condition and no table or figure for these MNIST runs. "
            "On a 10,000-case test set, the 7-error gap between the distilled student (74) and the large net (67) is smaller than the roughly 11.8-error scale obtained by combining the separate count uncertainties (about 8.2 and 8.6 errors), and a proper paired comparison cannot be reconstructed from the two totals alone; training-run variation is also unreported. "
            "The large 72-error drop from 146 to 74 exceeds that test-sampling scale, so this ticket does not claim the main drop is noise. The flaw is narrower: the precision implied by 'close to' the large net and the word 'significantly' for the temperature range, which the logit-matching section then uses as empirical support for intermediate temperatures helping very small students, cannot be verified from what is reported."
        ),
        "anchors": [
            {
                "exact_quote": "by up to two pixels in any direction. This net achieved 67 test",
                "location": "Preliminary experiments on MNIST",
                "source_kind": "text"
            },
            {
                "exact_quote": "linear hidden units and no regularization achieved 146 errors. But if",
                "location": "Preliminary experiments on MNIST",
                "source_kind": "text"
            },
            {
                "exact_quote": "temperature of 20, it achieved 74 test errors. This shows that soft",
                "location": "Preliminary experiments on MNIST",
                "source_kind": "text"
            },
            {
                "exact_quote": "2.5 to 4 worked significantly better than higher or lower",
                "location": "Preliminary experiments on MNIST",
                "source_kind": "text"
            },
            {
                "exact_quote": "the knowledege in the cumbersome model, intermediate temperatures work",
                "location": "Matching logits is a special case of distillation",
                "source_kind": "text"
            }
        ],
        "math_or_logic_trace": (
            "Hardcoded counts: large = 67, small unregularized = 146, distilled = 74 errors. The drop 146-74 = 72 errors (49.3151%) is large, while the gap 74-67 = 7 errors is small. "
            "With n_test = 10000, the binomial standard error in count units, sqrt(n p (1-p)) with p = errors/n, is about 8.2 for 67 errors, 12.0 for 146, and 8.6 for 74; combining the 67 and 74 scales independently gives sqrt(8.2^2 + 8.6^2) = 11.8 errors, larger than the 7-error gap. "
            "This independent calculation is only a scale check: the models share the same test cases, so a paired test would need the discordant-case counts, which are not reported, and repeated training runs would be needed to gauge run-to-run variation. "
            "For the 2.5-4 temperature claim no error counts at any temperature are reported at all, so neither the size of the advantage nor any significance statement can be recomputed. The 146-to-74 comparison (independent scale about 14.7 errors) is well beyond test-sampling noise, which is why the impact is weakening rather than overturning the main drop."
        ),
        "verification_script": script2,
        "verification_stdout": out2,
        "related_flag_ids": []
    }
]

# Assert every anchor is an exact substring of parsed/paper.md
for t in tickets:
    for a in t["anchors"]:
        assert a["exact_quote"] in paper, f"ANCHOR NOT FOUND: {a['exact_quote']!r}"

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Re-derived the high-temperature logit gradient: with zero-meaned teacher and student logits the first-order softmax expansion gives (1/(N T^2))(z_i - v_i), matching the paper, and the T^2 rescaling of soft-target gradients follows at leading order; no math-derivation error was found in the core C5 formula.",
        "Numerically checked the exact softmax gradient against the high-temperature approximation at several temperatures; agreement improves as T grows and is poor at low T, consistent with the paper presenting the logit-matching equivalence only as a high-temperature limit under the zero-meaned-logits condition.",
        "Recomputed the missing-digit arithmetic from the reported counts: 996/1010 = 98.6139% of test 3s correct after bias tuning, non-3 errors changing from 73 to 95, and the 47.3% to 13.2% fall for the 7s-and-8s-only transfer set.",
        "Recomputed MNIST count scales for 67, 146, and 74 errors on a 10,000-case test set (standard errors about 8.2, 12.0, and 8.6 errors); the 72-error drop exceeds test-sampling noise while the 7-error gap to the large net does not exceed the combined scale, and no paired discordant counts or repeated runs are reported.",
        "Read the full Preliminary experiments on MNIST section and confirmed it contains no table or figure and no per-temperature error counts, seeds, repeated runs, spread, or statistical test behind the statement that temperatures 2.5 to 4 worked significantly better for the 30-unit student.",
        "Triaged all 7 deterministic forensics flags: they are table percentage-sum checks on accuracy and word-error-rate columns for alternative systems (Tables 1, 3, 4, and 5), which are per-system rates rather than shares that should sum to 100%, and they fall outside this packet's MNIST/logit-theory scope, so no ticket was opened for them."
    ]
}

out_path = pathlib.Path("analysis/pkt_c0671124ad23_submission.json")
out_path.write_text(json.dumps(submission, indent=2) + "\n")
print(f"WROTE {out_path}")
