import json, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_12d83e24b968/data/papers/arxiv_1711_07319_5dcb7e3344")
paper = (root / "parsed/paper.md").read_text()

def anchor(quote, location, kind):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote[:120]}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

script1 = """# Numbers hardcoded from Table 11 (single vs ensembled AP) and Table 9 (next competitor on test-challenge).
single_dev = 72.1
ensemble_dev = 73.0
single_minival = 72.7
ensemble_minival = 74.5
ensemble_challenge = 72.1
single_challenge = None  # Table 11 shows '-' for single CPN on test-challenge
next_challenge = 71.4  # oks* AP in Table 9

print(f"test-dev ensemble gain = {ensemble_dev - single_dev:.1f} AP")
print(f"minival ensemble gain = {ensemble_minival - single_minival:.1f} AP")
print(f"test-challenge margin over next listed competitor = {ensemble_challenge - next_challenge:.1f} AP")
print(f"single-model test-challenge AP reported = {single_challenge}")
"""

script2 = """# Numbers hardcoded from Table 2 (detector sweep), Table 3 (ResNet-50 CPN ablation), Table 8 (larger input), and Table 11 (final single CPN).
ablation_minival = 69.4
detector_matched_minival = 69.8  # Table 2 row with person AP 62.9, starting from the 69.4 ablation score
final_single_minival = 72.7  # Table 11, single CPN with ResNet-Inception backbone in Tables 9-11
larger_input_minival = 71.6  # Table 8, ResNet-50 CPN at 384x288 input

print(f"ablation to final single-model minival jump = {final_single_minival - ablation_minival:.1f} AP")
print(f"detector upgrade alone in Table 2 (person AP 55.3 to 62.9) = {detector_matched_minival - ablation_minival:.1f} AP")
print(f"remaining gap after detector upgrade = {final_single_minival - detector_matched_minival:.1f} AP")
print(f"larger-input ResNet-50 result in Table 8 = {larger_input_minival:.1f} AP (final input size not stated in Tables 9-11)")
"""

ticket1 = {
    "violation_type": "other",
    "severity": "high",
    "title": "Abstract and conclusion present ensembled CPN+ scores without identifying them as ensemble results",
    "summary": "The abstract, introduction and conclusion report 73.0 AP on COCO test-dev and 72.1 AP on COCO test-challenge as results of the proposed algorithm, without saying these are ensemble scores. The results section and Table 11 show that a single CPN model scores 72.1 AP on test-dev and has no reported single-model score on test-challenge (shown as '-'), while the ensembled CPN+ models score 73.0 and 72.1. Ensembling adds 0.9 AP on test-dev and 1.8 AP on the minival split, both larger than the 0.7 AP margin over the next listed competitor (oks*, 71.4 AP) in the test-challenge table, so the paper does not show that a single model would keep the same test-challenge ranking. The full ensembled system still leads the listed tables, but the headline presentation overstates what was shown for a single model.",
    "headline": "The headline scores come from an ensemble of models, not a single model",
    "impact_tier": "major",
    "claim_ids": ["C1", "C5"],
    "direction": "weakens",
    "anchors": [
        anchor("we achieve state-of-art results on the COCO keypoint benchmark, with average precision at 73.0 on the COCO test-dev dataset and 72.1 on the COCO test-challenge dataset, which is a 19% relative improvement compared with 60.5 from the COCO 2016 keypoint challenge.", "Abstract", "text"),
        anchor("Without extra data involved in training, we achieve 72.1 AP using a single model of CPN and 73.0 using ensembled models of CPN with different ground truth heatmaps.", "Results on MS COCO Keypoints Challenge", "text"),
        anchor("| Ours (CPN) | 72.7 | 72.1 | - |", "Table 11", "table"),
        anchor("| Ours (CPN+) | 74.5 | 73.0 | 72.1 |", "Table 11", "table"),
        anchor("``+'' indicates ensembled model.", "Table 11 caption", "table"),
        anchor("| oks* | 71.4 | 89.4 | 78.1 | 65.9 | 79.1 | 77.2 | 93.6 | 83.4 | 71.8 | 84.5 |", "Table 9", "table"),
    ],
    "math_or_logic_trace": "From Table 11: ensembled minus single on test-dev = 73.0 - 72.1 = 0.9 AP; on minival = 74.5 - 72.7 = 1.8 AP. Single-model test-challenge AP is '-' (not reported) while ensembled AP is 72.1. From Table 9, the next competitor oks* has 71.4 AP, so the ensembled test-challenge margin is only 72.1 - 71.4 = 0.7 AP, smaller than both observed ensemble gains (0.9 and 1.8 AP). Therefore a single-model test-challenge ranking cannot be inferred, and the abstract/conclusion wording that attaches the ensemble scores to the algorithm generally, with no ensemble qualifier, is misleading even though the results section and tables disclose the '+' ensembling.",
    "verification_script": script1,
    "verification_stdout": "test-dev ensemble gain = 0.9 AP\nminival ensemble gain = 1.8 AP\ntest-challenge margin over next listed competitor = 0.7 AP\nsingle-model test-challenge AP reported = None\n",
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "identification_flaw",
    "severity": "medium",
    "title": "Final tables change the pose backbone and detector together without isolating either effect",
    "summary": "The ablation experiments use a ResNet-50 pose model with a detector whose person AP is 55.3 on COCO minival and reach 69.4 AP. The final leaderboard tables switch to a ResNet-Inception pose backbone and a stronger detector whose person AP is 62.9, and the single final model reaches 72.7 AP on minival. In the detector sweep, raising the detector to the same 62.9 person AP raises the 69.4 ablation score only to 69.8 AP (+0.4). That leaves a +2.9 AP gap between the detector-matched ablation score and the final single-model score that is not isolated between the backbone change and any other undisclosed final settings (for example, the final input size is not stated in the results section or the final table captions, even though a larger input alone gives 71.6 AP for the ResNet-50 model in Table 8). The tables therefore support a claim about the full submitted system, but cannot by themselves credit the jump from the ablation results to the final scores to the proposed CPN design alone.",
    "headline": "Final results use upgraded components, so the gain cannot be credited to the proposed network alone",
    "impact_tier": "major",
    "claim_ids": ["C1", "C5"],
    "direction": "weakens",
    "anchors": [
        anchor("we use the same detector with a general AP of 41.1 and person AP of 55.3 on the COCO minival dataset in the ablation experiments by default", "Person Detector ablation", "text"),
        anchor("| CPN (ResNet-50) | 69.4 | 6.20G | 102 MB |", "Table 3", "table"),
        anchor("CPN and CPN+ in this table all use the backbone of ResNet-Inception \\cite{resinc} framework.", "Table 9 caption", "table"),
        anchor("The human detector of Ours+ is a detector that has an AP of 62.9 of human class on COCO minival dataset.", "Table 9 caption", "table"),
        anchor("| ensemble-2 | 52.1 | 62.9 | 74.7 | 69.8 |", "Table 2", "table"),
        anchor("| FPN-2 | 41.1 | 55.3 | 67.0 | 69.4 |", "Table 2", "table"),
        anchor("| Ours (CPN) | 72.7 | 72.1 | - |", "Table 11", "table"),
    ],
    "math_or_logic_trace": "Ablation single CPN (ResNet-50, detector person AP 55.3): 69.4 minival AP (Table 3). Final single CPN (ResNet-Inception per caption, detector person AP 62.9): 72.7 minival AP (Table 11), a jump of 72.7 - 69.4 = 3.3 AP with two system components changed at once. Table 2 detector sweep starting at the same 69.4 score reaches only 69.8 when detector person AP rises 55.3 -> 62.9, i.e. 69.8 - 69.4 = +0.4 AP. Residual gap = 72.7 - 69.8 = 2.9 AP, which the paper does not decompose between the ResNet-Inception backbone and other final settings; Table 8 also shows input size alone can move the ResNet-50 model to 71.6 AP, and the final input size is not stated for Tables 9-11. Hence the final-vs-ablation gain is not identified as an effect of the CPN design.",
    "verification_script": script2,
    "verification_stdout": "ablation to final single-model minival jump = 3.3 AP\n" + "detector upgrade alone in Table 2 (person AP 55.3 to 62.9) = 0.4 AP\n" + "remaining gap after detector upgrade = 2.9 AP\n" + "larger-input ResNet-50 result in Table 8 = 71.6 AP (final input size not stated in Tables 9-11)\n",
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the relative-improvement claim: (72.1 - 60.5) / 60.5 = 19.17% (rounds to the stated 19% for the test-challenge score), while (73.0 - 60.5) / 60.5 = 20.66% for the test-dev score; treated as challenge-based wording rather than a separate ticket because the challenge mapping is the intended comparison to the COCO 2016 keypoint challenge winner.",
        "Cross-checked Table 11 against Tables 9 and 10: single CPN 72.7 minival / 72.1 test-dev / not reported on test-challenge; ensembled CPN+ 74.5 / 73.0 / 72.1 — all matching values are consistent across the three tables.",
        "Verified Table 9 and Table 10 rankings and bolding by column: Ours+ has the highest AP in each table (72.1 test-challenge, 73.0 test-dev); the two columns where a competitor wins in Table 9 (AP_l 79.2 and AR_l 85.0 for bangbangren+*) are correctly bolded for that competitor, and the tied AR@.5 value 95.1 in Table 10 is bolded for both Ours rows.",
        "Checked basic numerical bounds in Tables 9 and 10 (all values <= 100, AP <= AP@.5, AP@.5 >= AP@.75, AR <= AR@.5): no violations found; Mask-RCNN AR entries are reported as '-' rather than numbers.",
        "Checked extra-data (*) and ensemble (+) flags: Table 9 caption explains that FAIR Mask R-CNN, oks, bangbangren and G-RMI use extra data and all four rows are starred, while Ours+ is unstarred but marked ensembled; Table 10 stars only G-RMI* among competitors and explains '*' and '+'; no undisclosed extra-data claim for the authors' models was found (results text states no extra data in training).",
        "Compared final-table configuration (ResNet-Inception backbone, detector person AP 62.9) with ablation configuration (ResNet-50, detector person AP 55.3, 69.4 minival AP) and the Table 2 detector sweep and Table 8 input-size results to assess whether the final gain is isolated — it is not; see the second ticket.",
        "Reviewed forensics.json (0 flags) and found no replication files to check code against; all verification was done with standalone scripts hardcoding the cited table numbers.",
    ],
}

out = root / "analysis/pkt_09083522aee5_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n")
print(f"wrote {out}")
