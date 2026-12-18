import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_30fe301daed7/data/papers/arxiv_1912_13318_f72553a298")
paper = (root/"parsed/paper.md").read_text()

def anchor(quote, location, kind="text"):
    assert quote in paper, quote
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

script1 = """# Numbers hardcoded from the paper: Table 4 and the SROIE dataset description.
# SROIE test set: 347 receipts, 4 fields per receipt (company, date, address, total).
# LayoutLM_LARGE F1 = 0.9524; leaderboard first-place F1 = 0.9402.
p_layout = 0.9524
p_leader = 0.9402
n_entities = 347 * 4
tp_layout = round(p_layout * n_entities)
tp_leader = round(p_leader * n_entities)
print(f"difference = {p_layout - p_leader:.4f}")
print(f"entities = {n_entities}")
print(f"layout_correct_entities = {tp_layout} ({tp_layout / n_entities:.4f})")
print(f"leaderboard_correct_entities = {tp_leader} ({tp_leader / n_entities:.4f})")
print(f"gap_in_entities = {tp_layout - tp_leader}")
"""

stdout1 = """difference = 0.0122
entities = 1388
layout_correct_entities = 1322 (0.9524)
leaderboard_correct_entities = 1305 (0.9402)
gap_in_entities = 17"""

script2 = """# Numbers hardcoded from the paper: Table 4 and the SROIE dataset description.
# SROIE test set: 347 receipts, 4 fields per receipt (company, date, address, total).
# LayoutLM_LARGE F1 = 0.9524; leaderboard first-place F1 = 0.9402.
import math

p1 = 0.9524
p2 = 0.9402
n = 347 * 4
diff = p1 - p2
se = math.sqrt(p1 * (1 - p1) / n + p2 * (1 - p2) / n)
z = diff / se
p_two_sided = math.erfc(abs(z) / math.sqrt(2))
print(f"difference = {diff:.4f}")
print(f"entities_per_comparison = {n}")
print(f"standard_error_unpaired = {se:.6f}")
print(f"z = {z:.4f}")
print(f"two_sided_p = {p_two_sided:.4f}")
print(f"95pct_ci_low = {diff - 1.96 * se:.4f}")
print(f"95pct_ci_high = {diff + 1.96 * se:.4f}")
"""

stdout2 = """difference = 0.0122
entities_per_comparison = 1388
standard_error_unpaired = 0.008554
z = 1.4263
two_sided_p = 0.1538
95pct_ci_low = -0.0046
95pct_ci_high = 0.0290"""

ticket1 = {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Leaderboard comparison after perfect-transcription preprocessing is not shown to be like-for-like",
    "summary": "The authors say they used ground-truth (perfect) transcription to remove text-recognition errors, then present 95.24% against the competition winner's 94.02% in the abstract and call it better than first place. The paper never states that the winning competition entry received those same perfect transcripts, and it only mentions preparing the training data this way, leaving the test input unclear. The internal comparison with the text-only models run in the same way may still be informative, but the headline claim to have beaten the leaderboard winner on receipt understanding is not established on a like-for-like basis.",
    "headline": "The receipt leaderboard win is claimed after perfect transcripts replace error-prone text recognition, with no proof the winner had perfect transcripts",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("receipt understanding (from 94.02 to 95.24)", "Abstract"),
        anchor("we would like to eliminate the effect of incorrect OCR results", "Results > Receipt Understanding"),
        anchor("we pre-process the training data by using the ground truth OCR", "Results > Receipt Understanding"),
        anchor("which is significantly better than the first place in the competition leaderboard", "Results > Receipt Understanding"),
        anchor("$LayoutLM_{\\rm LARGE}$ (11M, 1 epoch) | \\bf 0.9524 | \\bf 0.9524 | \\bf 0.9524 | 343M", "Table 4", "table"),
        anchor("| Baseline | Ranking $1^{st}$ in SROIE | 0.9402 | 0.9402 | 0.9402 | - |", "Table 4", "table"),
    ],
    "math_or_logic_trace": "Logic trace: (1) The receipt results paragraph states the aim was to eliminate the effect of incorrect OCR results and that the training data were pre-processed using ground-truth OCR. (2) The abstract nevertheless presents the receipt result as going from 94.02 to 95.24, and the results paragraph calls 0.9524 significantly better than the first place in the competition leaderboard. (3) Nowhere in these passages does the paper state that the leaderboard entry was produced from the same ground-truth transcripts, nor does it clearly state whether ground-truth OCR was also used for the test receipts. Arithmetic at stake, from Table 4 and 347 test receipts with 4 fields each (1388 fields): 0.9524-0.9402=0.0122, i.e. 1322 versus 1305 correct fields, a gap of only 17 fields, so a change in input-transcription condition could plausibly overturn the exterior comparison. Conclusion: the claim to beat the leaderboard winner is not established like-for-like; this does not by itself invalidate the separate internal comparison between LayoutLM and the text-only models evaluated under the authors' own preprocessing.",
    "verification_script": script1,
    "verification_stdout": stdout1,
    "related_flag_ids": []
}

ticket2 = {
    "violation_type": "non_significant_spin",
    "severity": "medium",
    "title": "A 1.22-point receipt lead is called significantly better with no statistical test reported",
    "summary": "The best receipt score exceeds the leaderboard score by only 1.22 percentage points, about 17 of 1,388 test fields (347 receipts times 4 fields). The paper reports a single score for each model, with no repeated runs, spread, paired per-field results, or statistical test, yet describes the lead as significantly better. A simple unpaired calculation from the reported scores gives a 95% interval that includes no difference. That calculation does not prove a paired test would fail, but it shows the word significantly is unsupported by anything reported in the paper.",
    "headline": "Paper calls a small receipt lead significant even though no significance test is reported",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("achieve an F1 score of 0.9524", "Results > Receipt Understanding"),
        anchor("which is significantly better than the first place in the competition leaderboard", "Results > Receipt Understanding"),
        anchor("The dataset contains 626 receipts for training and 347 receipts for testing.", "Fine-tuning Dataset > The SROIE Dataset"),
        anchor("Each receipt is labeled with four types of entities which are \\{company, date, address, total\\}.", "Fine-tuning Dataset > The SROIE Dataset"),
        anchor("| Baseline | Ranking $1^{st}$ in SROIE | 0.9402 | 0.9402 | 0.9402 | - |", "Table 4", "table"),
    ],
    "math_or_logic_trace": "Numbers hardcoded in the verification script from Table 4 and the dataset description: p1=0.9524, p2=0.9402, n=347*4=1388 fields per comparison (the largest field count implied by the paper; any missing fields would widen uncertainty further). Difference=0.0122. Unpaired standard error = sqrt(p1(1-p1)/n + p2(1-p2)/n)=0.008554, giving z=1.4263, two-sided p=0.1538, and a 95% interval of -0.0046 to 0.0290, which includes zero. The paper reports no paired per-field outcomes, discordant-field counts, repeated fine-tuning runs, or run-to-run spread from which a valid significance claim could be reproduced. Caveat: a paired test on the same fields could in principle differ from this unpaired calculation, so the flaw is that significance is asserted with no supporting test or variability evidence in the paper, not a proof that every possible paired test would be non-significant.",
    "verification_script": script2,
    "verification_stdout": stdout2,
    "related_flag_ids": []
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Checked every row of Table 4 (SROIE receipts): Precision, Recall and F1 are equal in each row, so the harmonic-mean identity holds trivially, and each reported value matches an integer correct-field count out of 1,388 fields (347 test receipts times 4 fields: company, date, address, total). The equal Precision, Recall and F1 pattern is therefore consistent with fixed-slot scoring at that denominator and was not opened as an impossible-statistic ticket.",
        "Recomputed the headline receipt gap in Table 4: 0.9524 minus 0.9402 equals 0.0122, corresponding to 1,322 versus 1,305 correct fields out of 1,388, a gap of 17 fields.",
        "Traced the ground-truth transcription wording across the Abstract, the SROIE dataset description, and the Receipt Understanding results, and checked whether the same input condition is stated for the leaderboard entry; it is not, and the text mentions pre-processing the training data while leaving the test input unclear.",
        "Ran a standalone unpaired two-proportion calculation for 0.9524 versus 0.9402 on 1,388 fields (standard error 0.008554, z=1.4263, two-sided p=0.1538, 95% interval -0.0046 to 0.0290) and checked the receipt section for repeated runs, spread, paired per-field results, or any significance test behind the word significantly; none is reported there.",
        "Checked duplicate values in Table 4 (for example two different models at 0.9416 and the leaderboard value 0.9402 also appearing for one LayoutLM variant) against integer counts out of 1,388; the duplicates correspond to the same integer count in a clustered range, so no ticket was opened for them.",
        "Triaged the sole deterministic forensics flag, a percentage-sum flag on the document-classification accuracy table in Table 5, and dismissed it because per-model accuracies are not shares of a whole and are not expected to sum to 100%.",
        "Checked the SROIE dataset sizes and field definitions used in the calculations (347 test receipts and four field types) against the Fine-tuning Dataset section, and checked that no replication files were present to supply per-field predictions or repeated runs."
    ]
}

out = root/"analysis/pkt_6c9f8adbffd4_submission.json"
out.write_text(json.dumps(submission, indent=2))
print(f"wrote {out}")
