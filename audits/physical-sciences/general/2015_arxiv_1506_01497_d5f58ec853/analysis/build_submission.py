import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_5ad26015aca7/data/papers/arxiv_1506_01497_d5f58ec853")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")

def anchor(quote, location, kind):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, cwd="/tmp")
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()

s1 = """# Numbers are mAP percentages from the VOC 2007 VGG-16 results table and its footnote.
ss_reported = 66.9
ss_released_repo = 68.1
rpn_unshared = 68.5
rpn_shared = 69.9
print(f"shared_gap_vs_reported={rpn_shared - ss_reported:.1f}")
print(f"shared_gap_vs_released_repo={rpn_shared - ss_released_repo:.1f}")
print(f"unshared_gap_vs_reported={rpn_unshared - ss_reported:.1f}")
print(f"unshared_gap_vs_released_repo={rpn_unshared - ss_released_repo:.1f}")
print(f"baseline_difference={ss_released_repo - ss_reported:.1f}")
"""

s2 = """# Numbers are mAP percentages for the shared and unshared systems.
zf_shared = 59.9
zf_unshared = 58.7
vgg_shared = 69.9
vgg_unshared = 68.5
print(f"zf_shared_minus_unshared={zf_shared - zf_unshared:.1f}")
print(f"vgg_shared_minus_unshared={vgg_shared - vgg_unshared:.1f}")
# The unshared run stops after step 2 of 4. The shared run continues:
# step 3 fine-tunes proposal-specific layers and step 4 fine-tunes
# detector-specific layers again. Both changes move together.
print("steps_in_shared_only=3_and_4")
"""

s3 = """# Same fixed detector trained with Selective Search proposals (mAP percent).
with_duplicate_removal_300 = 56.8
with_duplicate_removal_1000 = 56.3
without_duplicate_removal_6000 = 55.2
zf_shared = 59.9
zf_unshared = 58.7
print(f"gap_300_vs_6000_no_removal={with_duplicate_removal_300 - without_duplicate_removal_6000:.1f}")
print(f"gap_1000_vs_6000_no_removal={with_duplicate_removal_1000 - without_duplicate_removal_6000:.1f}")
print(f"shared_vs_unshared_gap_for_scale={zf_shared - zf_unshared:.1f}")
print(f"proposal_count_ratio={6000 // 300}")
"""

s4 = """# Numbers are mAP percentages from the anchor and loss-weight ablation tables.
anchor_default_3x3 = 69.9
anchor_3scales_1ratio = 69.8
lambda_mAP = {0.1: 67.2, 1: 68.9, 10: 69.9, 100: 69.1}
print(f"anchor_equivalence_gap={anchor_default_3x3 - anchor_3scales_1ratio:.1f}")
values_1_to_100 = [lambda_mAP[1], lambda_mAP[10], lambda_mAP[100]]
print(f"lambda_range_1_to_100={max(values_1_to_100) - min(values_1_to_100):.1f}")
print(f"lambda_0p1_gap_vs_default={lambda_mAP[10] - lambda_mAP[0.1]:.1f}")
print(f"single_anchor_drops={anchor_default_3x3 - 65.8:.1f},{anchor_default_3x3 - 66.7:.1f}")
"""

tickets = [
    {
        "violation_type": "other",
        "severity": "high",
        "title": "VGG comparison uses the older weaker Selective Search score as the headline baseline",
        "headline": "A newer rival score in a footnote shrinks the VGG win",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "The VOC 2007 VGG-16 table compares the proposed system with a Selective Search score of "
            "66.9% mean average precision, and the text describes the new scores as above that baseline. "
            "A footnote to the same table says that using the authors' released code, the Selective Search "
            "result is higher, at 68.1%. Against 68.1%, the shared system's lead is 1.8 points rather than "
            "3.0 points, and the unshared system's lead is only 0.4 points rather than 1.6 points. The "
            "footnote discloses the newer number, but the main table and text still present the weaker "
            "66.9% score as the comparator, so the size of the improvement is overstated."
        ),
        "anchors": [
            anchor(r"$^\dag$: this number was reported in \cite{Girshick2015a}; using the repository provided by this paper, this result is higher (68.1).", "Experiments on PASCAL VOC, Performance of VGG-16, VOC 2007 VGG-16 results table footnote", "footnote"),
            anchor("Using RPN+VGG, the result is 68.5% for unshared features, slightly higher than the SS baseline.", "Experiments on PASCAL VOC, Performance of VGG-16", "text"),
            anchor("For the feature-shared variant, the result is 69.9%---better than the strong SS baseline, yet with nearly cost-free proposals.", "Experiments on PASCAL VOC, Performance of VGG-16", "text"),
            anchor(r"| SS | 2000 | 07 | 66.9$^\dag$ |", "VOC 2007 VGG-16 results table", "table"),
        ],
        "math_or_logic_trace": (
            "1) Table baseline as printed: 66.9. 2) Footnote baseline with the released code: 68.1. "
            "Difference = 68.1 - 66.9 = 1.2 points. 3) Shared system: 69.9 - 66.9 = 3.0 as printed, "
            "but 69.9 - 68.1 = 1.8 against the released-code baseline. 4) Unshared system: "
            "68.5 - 66.9 = 1.6 as printed, but 68.5 - 68.1 = 0.4 against the released-code baseline. "
            "The direction of the shared-system result does not change, but its reported margin is "
            "inflated by 1.2 points and the unshared margin is inflated fourfold in relative terms."
        ),
        "verification_script": s1,
        "verification_stdout": run(s1),
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "medium",
        "title": "Shared-versus-unshared gain is attributed to proposal quality although extra training steps also change",
        "headline": "Extra retraining, not just sharing, may explain the gain",
        "impact_tier": "major",
        "claim_ids": ["C2", "C3"],
        "direction": "weakens",
        "summary": (
            "The paper compares a shared system scoring 59.9% with an unshared system scoring 58.7% on the "
            "smaller network, and 69.9% with 68.5% on VGG-16, and explains the gain as improved proposal "
            "quality from using detector-tuned features. But the unshared run stops after step 2 of the "
            "four-step training procedure, while the shared run continues through step 3, which retrains "
            "the proposal-specific layers, and step 4, which retrains the detector-specific layers again. "
            "So two things change together: features are shared and the detector gets an extra round of "
            "fine-tuning on new proposals. No test in the paper isolates proposal quality for shared versus "
            "unshared proposals with a fixed detector, unlike the plug-in tests used elsewhere. The scores "
            "themselves are reported correctly; the stated reason for the difference is not isolated."
        ),
        "anchors": [
            anchor("To do this, we stop after the second step in the 4-step training process.", "Experiments on PASCAL VOC, ablation experiments on the region proposal network", "text"),
            anchor("We observe that this is because in the third step when the detector-tuned features are used to fine-tune the RPN, the proposal quality is improved.", "Experiments on PASCAL VOC, ablation experiments on the region proposal network", "text"),
            anchor("In the third step, we use the detector network to initialize RPN training, but we fix the shared convolutional layers and only fine-tune the layers unique to RPN.", "Faster R-CNN, sharing features, four-step alternating training", "text"),
            anchor("Finally, keeping the shared convolutional layers fixed, we fine-tune the unique layers of Fast R-CNN.", "Faster R-CNN, sharing features, four-step alternating training", "text"),
        ],
        "math_or_logic_trace": (
            "Observed gaps: smaller network 59.9 - 58.7 = 1.2 points; VGG-16 69.9 - 68.5 = 1.4 points. "
            "Treatment assignment: unshared = stop after step 2; shared = steps 3 and 4 as well. "
            "Step 3 changes proposal-specific layers and step 4 changes detector-specific layers, so the "
            "1.2 and 1.4 point gaps are the joint effect of sharing, retrained proposal layers, and a "
            "retrained detector. Attributing the whole gap to improved proposal quality requires a "
            "comparison holding the detector fixed, which the paper does not report for shared versus "
            "unshared proposals. This weakens the mechanism claim, not the descriptive scores."
        ),
        "verification_script": s2,
        "verification_stdout": run(s2),
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "low",
        "title": "Claim that duplicate removal does not harm accuracy rests on a test that also changes proposal count twenty-fold",
        "headline": "Removing duplicate removal was not tested on its own",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "For a detector trained with Selective Search proposals, the paper says that using 6,000 proposals "
            "without duplicate removal gives a comparable score of 55.2% and suggests duplicate removal does "
            "not harm accuracy. In the same table, that fixed detector scores 56.8% with 300 proposals with "
            "duplicate removal and 56.3% with 1,000 proposals, so the no-removal score is 1.6 and 1.1 points "
            "lower. The comparison also changes the proposal count from 300 to 6,000 at the same time as it "
            "turns duplicate removal off, and the table has no same-count comparison. The separate suggestion "
            "about fewer false alarms is not backed by any false-alarm count in the table."
        ),
        "anchors": [
            anchor("On the other extreme, using the top-ranked 6000 RPN proposals (without NMS) has a comparable mAP (55.2%), suggesting NMS does not harm the detection mAP and may reduce false alarms.", "Experiments on PASCAL VOC, ablation experiments on the region proposal network", "text"),
            anchor("| SS | 2000 | RPN+ZF | 300 | 56.8 |", "VOC 2007 ZF results and ablation table", "table"),
            anchor("| SS | 2000 | RPN+ZF | 1000 | 56.3 |", "VOC 2007 ZF results and ablation table", "table"),
            anchor("| SS | 2000 | RPN+ZF (no NMS) | 6000 | 55.2 |", "VOC 2007 ZF results and ablation table", "table"),
        ],
        "math_or_logic_trace": (
            "Fixed Selective-Search-trained detector: 56.8% at 300 proposals with duplicate removal, "
            "56.3% at 1,000 with removal, 55.2% at 6,000 without removal. Gaps to the no-removal score are "
            "56.8 - 55.2 = 1.6 points and 56.3 - 55.2 = 1.1 points, the same size as the 1.2 point "
            "shared-versus-unshared gap the paper treats as meaningful. Proposal count changes by a factor "
            "of 20 (6,000 / 300) together with removal status, so the effect of removal alone is not "
            "identified, and 'comparable' understates the observed drop."
        ),
        "verification_script": s3,
        "verification_stdout": run(s3),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Equivalence, insensitivity, and small-gap claims are drawn from single stochastic runs with no variability reported",
        "headline": "Same-score and insensitive claims rest on one run each",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Training in this paper is stochastic: new layers start from random weights and each training "
            "batch randomly samples 256 anchors. Yet each ablation cell is reported once, with no repeated "
            "runs, spread, or seed information. On that basis the paper calls 69.8% and 69.9% 'as good as' "
            "each other and describes the result as insensitive to the loss weight, even though the gaps "
            "invoked are as small as 0.1 to 1.0 points and outside one tested range the loss-weight score "
            "falls by 2.7 points. The single-run scores are what they are, but equivalence and insensitivity "
            "are general claims that one run per setting cannot establish."
        ),
        "anchors": [
            anchor("Using just 3 scales with 1 aspect ratio (69.8%) is as good as using 3 scales with 3 aspect ratios on this dataset", "Experiments on PASCAL VOC, sensitivities to hyper-parameters", "text"),
            anchor(r"This demonstrates that the result is insensitive to $\lambda$ in a wide range.", "Experiments on PASCAL VOC, sensitivities to hyper-parameters", "text"),
            anchor("Instead, we randomly sample 256 anchors in an image to compute the loss function of a mini-batch", "Faster R-CNN, training region proposal networks", "text"),
            anchor("We randomly initialize all new layers by drawing weights from a zero-mean Gaussian distribution with standard deviation 0.01.", "Faster R-CNN, training region proposal networks", "text"),
        ],
        "math_or_logic_trace": (
            "Anchor gap: 69.9 - 69.8 = 0.1 points, described as 'as good as'. Loss-weight scores at 1, 10, "
            "and 100 are 68.9, 69.9, and 69.1, a range of exactly 1.0 point, described as insensitive; at "
            "0.1 the score is 67.2, which is 2.7 points below the default. Single-anchor scores are 65.8 "
            "and 66.7, drops of 4.1 and 3.2 points. With random initialization and random batch sampling "
            "and one reported run per cell, a 0.1 point gap cannot support an equivalence conclusion and "
            "a 1.0 point range cannot support a general insensitivity conclusion without run-to-run spread."
        ),
        "verification_script": s4,
        "verification_stdout": run(s4),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the mean of the 20 per-class scores in the detailed VOC 2007 and VOC 2012 VGG-16 tables; every reported overall score matches after rounding to one decimal",
        "Checked the COCO-plus-VOC row in the detailed VOC 2007 table category by category; it is the highest score in all 20 categories, as the text states",
        "Recomputed every stated VOC difference: shared versus Selective Search and EdgeBoxes on ZF, shared versus unshared, train-test proposal mismatch, no-classification and no-regression ablations, VGG versus Selective Search, anchor settings, loss-weight settings, and one-stage versus two-stage (58.7 minus 53.9 equals the stated 4.8)",
        "Compared the VGG Selective Search baseline in the main table with the released-code score given in its footnote and recomputed both margins",
        "Traced the four-step training description to check what else changes between the shared and unshared systems besides feature sharing",
        "Checked the duplicate-removal ablation against the same-count rows in the same table and recomputed the gaps",
        "Searched the paper text for repeated runs, seeds, and variability reporting for the ablation tables and found single scores per setting alongside randomly initialized layers and randomly sampled training batches",
        "Verified that each verification script is standalone with all numbers hardcoded and ran each script to capture its output"
    ],
}

out = root / "analysis/pkt_4aca22b24b6a_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"][:60], "||", t["verification_stdout"].replace("\n", "; "))
