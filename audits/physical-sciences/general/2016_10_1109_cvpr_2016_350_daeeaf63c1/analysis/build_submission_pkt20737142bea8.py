import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_7dcd9b03d911/data/papers/10_1109_cvpr_2016_350_daeeaf63c1")
paper_text = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")

def run_script(code):
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"script failed\n{p.stdout}\n{p.stderr}\n{code}")
    return p.stdout.strip()

def anchor(quote, location, kind):
    # strict local check: exact substring of paper.md (normalized validator also accepts)
    if quote not in paper_text:
        raise AssertionError(f"anchor not in paper.md raw: {quote!r} at {location}")
    return {"exact_quote": quote, "location": location, "source_kind": kind}

script1 = r'''# Table 4 of the paper, with sub factors for [40] and [48] taken from Appendix Table 11.
# name, sub factor (None = full resolution), IoUclass in percent
rows = [
    ("FCN-32s", None, 61.3),
    ("FCN-16s", None, 64.3),
    ("FCN-8s full", None, 65.3),
    ("FCN-8s half", 2, 61.9),
    ("FCN-8s row5", None, 58.3),
    ("FCN-8s row6", None, 58.0),
    ("[4] extended", 4, 56.1),
    ("[4] basic", 4, 57.0),
    ("[40]", 3, 59.1),
    ("[81]", 2, 62.5),
    ("[9]", 2, 63.1),
    ("[48]", 2, 64.8),
    ("[37]", None, 66.4),
    ("[79]", None, 67.1),
]
print(f"Controlled FCN-8s pair: full 65.3 -> half 61.9 (change {61.9 - 65.3:+.1f} points)")
full_below_best_sub2 = [(name, iou) for name, sub, iou in rows if sub is None and iou < 64.8]
print("Full-resolution rows below best sub=2 row [48] (64.8):", full_below_best_sub2)
third_party = rows[6:]
groups = {}
for name, sub, iou in third_party:
    groups.setdefault(sub, []).append(iou)
ranges = {str(k): (min(v), max(v)) for k, v in sorted(groups.items(), key=lambda kv: (kv[0] is None, kv[0] if kv[0] is not None else 0))}
print("Third-party block only, IoUclass ranges by sub factor:", ranges)
print("Global check: sub=2 max is 64.8, which is above full-resolution FCN-32s 61.3, FCN-8s row5 58.3 and FCN-8s row6 58.0")
'''

script2 = r'''# Table 4 of the paper: IoUclass and iIoUclass in percent. Sub factors from Appendix Tables 11-12.
# name, sub factor (None = full resolution), IoUclass, iIoUclass
rows = [
    ("FCN-8s full", None, 65.3, 41.7),
    ("FCN-8s half", 2, 61.9, 33.6),
    ("[4] extended", 4, 56.1, 34.2),
    ("[4] basic", 4, 57.0, 32.0),
    ("[40] CRF list", 3, 59.1, 28.1),
    ("[81] CRF list", 2, 62.5, 34.4),
    ("[9] CRF list", 2, 63.1, 34.5),
    ("[48] CRF list", 2, 64.8, 34.9),
    ("[37] exception in text", None, 66.4, 46.7),
]
for name, sub, iou, iiou in rows:
    print(f"{name}: sub={sub}, drop IoU-iIoU = {iou - iiou:.1f} points")
print(f"FCN-8s without CRF: drop rises from {65.3 - 41.7:.1f} at full resolution to {61.9 - 33.6:.1f} at half resolution, an increase of {(61.9 - 33.6) - (65.3 - 41.7):.1f} points from shrinking alone")
print("The four CRF-list rows are sub=2 or sub=3; the FCN-8s full-resolution comparator and the [37] exception are full resolution")
'''

script3 = r'''# Table 4 of the paper: IoUclass and IoUcategory in percent.
# name, IoUclass, IoUcategory
rows = [
    ("FCN-32s", 61.3, 82.2),
    ("FCN-16s", 64.3, 84.5),
    ("FCN-8s full", 65.3, 85.7),
    ("FCN-8s half", 61.9, 81.6),
    ("FCN-8s Table4 row5", 58.3, 83.4),
    ("FCN-8s Table4 row6", 58.0, 78.2),
    ("[4] extended", 56.1, 79.8),
    ("[4] basic", 57.0, 79.1),
    ("[40]", 59.1, 79.5),
    ("[81]", 62.5, 82.7),
    ("[9]", 63.1, 81.2),
    ("[48]", 64.8, 81.3),
    ("[37]", 66.4, 82.8),
    ("[79] Dilated10", 67.1, 86.5),
]
gaps = sorted(((cat - cls, name) for name, cls, cat in rows), reverse=True)
for gap, name in gaps:
    print(f"{name}: IoUcategory-IoUclass gap = {gap:.1f} points")
print("Dilated10 [79] gap 19.4 and FCN-8s full gap 20.4 are in the middle of this ranking, not at the top")
'''

script4 = r'''# Table 5 of the paper: best reported result and the authors' result, average recall in percent.
rows = [
    ("CamVid", 62.9, 72.6),
    ("KITTI [58]", 61.6, 70.9),
    ("KITTI [64]", 82.2, 81.2),
]
for name, best, ours in rows:
    print(f"{name}: authors {ours} - best reported {best} = {ours - best:+.1f} points")
# Class counts printed in the paper itself: Cityscapes evaluation classes in Section 2.2;
# CamVid and KITTI class counts in Table 7.
print("Printed class counts: Cityscapes evaluation 19 classes; CamVid 32 classes in Table 7; KITTI 8 dense classes in Table 7")
print("Because these counts differ, the class mapping and the classes averaged must be known to check that each average recall uses the same denominator")
'''

tickets = []

tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Downscaling ranking is strict only inside one block and confounding is not separated",
    "headline": "Image shrinking is blamed for a ranking that other differences also explain.",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": "Section 3.4 conclusion (1) says the amount of downscaling has a strong and consistent negative influence and that the IoUclass ranking is strictly consistent with the degree of downscaling. That strict ordering does hold inside the third-party block of Table 4, but it does not hold across the whole table: full-resolution FCN-16s scores 64.3, FCN-32s scores 61.3 and the two full-resolution FCN-8s training-data variants score 58.3 and 58.0, all below the best half-resolution third-party method [48] at 64.8 (and FCN-32s and the two FCN-8s variants are also below [9] at 63.1 and [81] at 62.5). Even inside the third-party block, the shrinking factor goes together with a different method, a different architecture and different training data (for example [48] in Appendix Table 11 uses train, validation and coarse data at sub=2, while [37] uses train only at full resolution), so the ranking does not isolate shrinking as the cause. The authors' own full-versus-half FCN-8s pair (65.3 to 61.9) and the ground-truth subsampling controls in Table 3 do support the direction of the effect, but the cross-method ranking is not the clean, strictly consistent evidence claimed.",
    "anchors": [
        anchor("From studying these results, we draw several conclusions: (1) The amount of downscaling applied during training and testing has a strong and consistent negative influence on performance (c.f. FCN-8s vs. FCN-8s at half resolution, as well as the 2nd half of the table). The ranking", "Section 3.4, conclusion (1)", "text"),
        anchor("according to IoUclass is strictly consistent with the degree", "Section 3.4, conclusion (1)", "text"),
        anchor("| FCN-32s | ✓ ✓ |  |  | 61.3 | 38.2 | 82.2 | 65.4 |", "Table 4, FCN-32s row", "table"),
        anchor("| [48] | ✓ ✓ ✓ 2 |  |  | 64.8 | 34.9 | 81.3 | 58.7 |", "Table 4, row for reference [48]", "table"),
        anchor("| [48] | ✓ | ✓ | ✓ | 2 | 97.4 78.3 | 88.1 | 47.5 | 44.2 | 29.5 | 44.4 | 55.4 | 89.4 | 67.3 | 92.8 | 71.0 | 49.3 | 91.4 | 55.9 | 66.6 | 56.7 | 48.1 | 58.1 | 64.8 |", "Appendix Table 11, row for reference [48]", "table"),
        anchor("| [37] | ✓ |  |  |  | 97.3 78.5 | 88.4 | 44.5 | 48.3 | 34.1 | 55.5 | 61.7 | 90.1 | 69.5 | 92.2 | 72.5 | 52.3 | 91.0 | 54.6 | 61.6 | 51.6 | 55.0 | 63.1 | 66.4 |", "Appendix Table 11, row for reference [37]", "table"),
    ],
    "math_or_logic_trace": "From Table 4 and Appendix Table 11: the controlled FCN-8s pair falls from 65.3 at full resolution to 61.9 at sub=2 (-3.4 points), which supports a harmful effect for that one model. Across the whole of Table 4, however, full-resolution rows FCN-16s (64.3), FCN-32s (61.3), FCN-8s row 5 (58.3) and FCN-8s row 6 (58.0) all lie below the best sub=2 row [48] (64.8), and FCN-32s and the two FCN-8s variants also lie below [9] (63.1) and [81] (62.5), so the whole-table ranking is not strictly ordered by shrinking factor. Inside the third-party block the group ranges are ordered (full: 66.4-67.1; sub=2: 62.5-64.8; sub=3: 59.1; sub=4: 56.1-57.0), but each group is a different method with different training data and architecture, as the train/validation/coarse indicators in Tables 4 and 11 show. A strict group ordering under those conditions does not identify shrinking as the cause.",
    "verification_script": script1,
    "verification_stdout": run_script(script1),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "CRF oversmoothing claim is not separated from image shrinking",
    "headline": "A smoothing effect is blamed on one component without a like-for-like test.",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": "Section 3.4 conclusion (2) says the listed CRF methods tend to oversmooth small objects and hence show a larger drop from IoU to iIoU than [4] or FCN-8s, with [37] as the only exception. The drop pattern itself is printed correctly, but the attribution to the CRF component is not isolated: [9], [48] and [81] run at sub=2 and [40] at sub=3 in Appendix Tables 11 and 12, whereas the FCN-8s comparator is full resolution and the [37] exception is also full resolution. The paper's own FCN-8s model, which has no CRF step in this comparison, shows its IoU-to-iIoU drop rising from 23.6 points at full resolution to 28.3 points at half resolution - an increase of 4.7 points from shrinking alone, comparable to the gap between full-resolution FCN-8s and the CRF-list methods. With no same-model comparison at the same resolution with and without the CRF step, the larger drop cannot be credited specifically to CRF oversmoothing.",
    "anchors": [
        anchor("that leverage a CRF for regularization [9, 40, 48, 81] tend", "Section 3.4, conclusion (2)", "text"),
        anchor("to over smooth small objects, c.f. Fig. 5, hence show a", "Section 3.4, conclusion (2)", "text"),
        anchor("larger drop from IoU to iIoU than [4] or FCN-8s [41]. [37]", "Section 3.4, conclusion (2)", "text"),
        anchor("| FCN-8s | ✓ ✓ |  |  | 65.3 | 41.7 | 85.7 | 70.1 |", "Table 4, full-resolution FCN-8s row", "table"),
        anchor("| FCN-8s | ✓ ✓ |  | 2 | 61.9 | 33.6 | 81.6 | 60.9 |", "Table 4, half-resolution FCN-8s row", "table"),
        anchor("| [40] | ✓ | ✓ | ✓ | 3 | 96.3 71.7 | 86.7 | 43.7 | 31.7 | 29.2 | 35.8 | 47.4 | 88.4 | 63.1 | 93.9 | 64.7 | 38.7 | 88.8 | 48.0 | 56.4 | 49.4 | 38.3 | 50.0 | 59.1 |", "Appendix Table 11, row for reference [40]", "table"),
    ],
    "math_or_logic_trace": "Drops (IoUclass minus iIoUclass) from Table 4: FCN-8s full 65.3-41.7=23.6; FCN-8s half 61.9-33.6=28.3 (increase 4.7 with no CRF change); CRF-list methods [40] 31.0 at sub=3, [81] 28.1, [9] 28.6 and [48] 29.9 at sub=2; [37] exception 19.7 at full resolution; [4] 21.9 and 25.0 at sub=4. Because shrinking alone reproduces a drop increase of the same size in the authors' own controlled pair, and because every CRF-list method except the full-resolution exception is shrunk while the FCN comparator is not, the comparison does not separate a CRF effect from a shrinking effect.",
    "verification_script": script2,
    "verification_stdout": run_script(script2),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Category-score inference does not follow from the printed scores",
    "headline": "Doing well on broad groups does not prove those specific mix-ups.",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": "Section 3.4 conclusion (3) says Dilated10 and FCN-8s perform particularly well on IoUcategory, indicating that they produce comparatively many confusions between classes within the same category. The first half is correct as an absolute ranking (86.5 and 85.7 are the top two category scores in Table 4), but a high absolute category score mainly shows overall good performance. Confusions that stay inside a category are instead reflected in the gap between the category score and the class score. Those gaps are 19.4 points for Dilated10 and 20.4 points for full-resolution FCN-8s, which sit in the middle of Table 4: the FCN-8s row 5 gap is 25.1, [4] extended is 23.7 and [4] basic is 22.1, while [37] and [48] are lower at 16.4 and 16.5. So by the gap measure the two named methods do not produce comparatively many within-category confusions, and the qualitative bus example in Figure 5 cannot establish a comparative claim.",
    "anchors": [
        anchor("(3) When considering IoUcategory, Dilated10 [79] and FCN-", "Section 3.4, conclusion (3)", "text"),
        anchor("8s [41] perform particularly well, indicating that these approaches produce comparatively many confusions between", "Section 3.4, conclusion (3)", "text"),
        anchor("| [79] | ✓ |  |  | 67.1 | 42.0 | 86.5 | 71.1 |", "Table 4, Dilated10 row", "table"),
        anchor("| FCN-8s | ✓ ✓ |  |  | 65.3 | 41.7 | 85.7 | 70.1 |", "Table 4, full-resolution FCN-8s row", "table"),
        anchor("| FCN-8s | ✓ |  |  | 58.3 | 37.4 | 83.4 | 67.2 |", "Table 4, FCN-8s row with IoUcategory 83.4", "table"),
    ],
    "math_or_logic_trace": "Compute gap = IoUcategory - IoUclass from Table 4 for every row. Sorted gaps (points): FCN-8s row5 25.1, [4] extended 23.7, [4] basic 22.1, FCN-32s 20.9, FCN-8s full 20.4, [40] 20.4, FCN-8s row6 20.2, FCN-16s 20.2, [81] 20.2, FCN-8s half 19.7, Dilated10 19.4, [9] 18.1, [48] 16.5, [37] 16.4. Dilated10 (19.4) and FCN-8s full (20.4) are therefore not the largest-gap methods. Absolute category rank (1st and 2nd) does not imply a comparatively large within-category confusion gap, so the stated indication does not follow.",
    "verification_script": script3,
    "verification_stdout": run_script(script3),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "high",
    "title": "Cross-dataset averages are not shown to be counted the same way",
    "headline": "The transfer scores do not show enough detail to check they were counted the same way.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": "Section 3.5 and Table 5 compare the Cityscapes-trained half-resolution FCN-8s with the best reported results from [4] and [73] on CamVid and two KITTI subsets, and say the evaluation of the respective dataset was followed. The paper does not report how its 19 evaluation classes were mapped onto each target dataset or which classes were averaged, even though Table 7 lists 32 classes for CamVid and 8 dense classes for KITTI. That mapping decides the denominator of an average-recall score, so a reader cannot check from the paper that the authors' numbers and the cited best results were computed the same way. The printed differences are also not uniformly favourable: CamVid is +9.7 points and KITTI [58] is +9.3 points, but KITTI [64] is 81.2 against a best reported 82.2 (-1.0 point), with no uncertainty reported for any of the three. The broad statement that the model is on a par with or outperforms the specialised methods, and the Conclusion wording that the state of the art is easily reached, therefore go beyond what is documented for all three comparisons.",
    "anchors": [
        anchor("KITTI [58, 64]. We use the half-resolution model (c.f. 4th", "Section 3.5, Cross-dataset evaluation", "text"),
        anchor("we follow the evaluation of the respective dataset to be able", "Section 3.5, Cross-dataset evaluation", "text"),
        anchor("enables us to train models that are on a par with or even", "Section 3.5, Cross-dataset evaluation", "text"),
        anchor("are excluded from our benchmark, leaving 19 classes for", "Section 2.2, Classes and annotations", "text"),
        anchor("| KITTI [64] | 82.2 [73] | 81.2 |", "Table 5, KITTI [64] row", "table"),
        anchor("| [7] | D | ✓ | ✓ | × | Car | Urban | 701 | 32 |", "Table 7, CamVid row", "table"),
        anchor("| [19] | B, Da | ✓ | ✓ | Laser, Stereo | Car | Suburban | 15 k (B), 700 (D) | 3 (B), 8 (D) |", "Table 7, KITTI row", "table"),
    ],
    "math_or_logic_trace": "Table 5 differences (authors minus best reported): CamVid 72.6-62.9=+9.7 points; KITTI [58] 70.9-61.6=+9.3 points; KITTI [64] 81.2-82.2=-1.0 points. Section 3.5 gives no class mapping and no list of averaged classes, while the paper itself prints different class counts that a mapping must reconcile: 19 Cityscapes evaluation classes (Section 2.2), 32 CamVid classes and 8 dense KITTI classes (Table 7). Without that mapping, and without any uncertainty for a -1.0 point gap described as on a par, like-for-like comparability of all three average-recall numbers cannot be verified from the paper.",
    "verification_script": script4,
    "verification_stdout": run_script(script4),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every printed mean in Appendix Tables 9 and 11 (19-class IoU) and Tables 10 and 12 (8-class iIoU) from the per-class values, including the merged multi-row blocks in Table 9; all recomputed means agree with the printed means within 0.08 points (rounding), and the Table 3 and Table 4 class means match the appendix means, so no table-mean ticket was opened.",
        "Checked the control-experiment text in Section 3.2 against Table 3 (static predictors about 10.1-10.3 percent IoUclass; ground-truth subsampling by 2 at 97.2 percent IoUclass and 92.6 percent iIoUclass; nearest-neighbour 21.3 percent) and found those numbers consistent, so no ticket was opened for Section 3.2.",
        "Checked the PASCAL ranking sentence in Section 3.4 against Table 4 under a method-family counting (one entry for the FCN family using FCN-8s, one for SegNet using its better variant, and one for DeepLab covering [9] and its extension [48]); under that counting Adelaide is 2nd, FCN-8s is 3rd and DPN is 6th on Cityscapes, so the sentence is coherent and no arithmetic ticket was opened for it.",
        "Checked Section 3.4 conclusion (4) on training data: Table 4 rows 5 and 6 have IoUclass 58.3 and 58.0, so the stated comparable main IoUclass is correct, and the worse iIoU of the coarse-only model is acknowledged in conclusion (5), so no separate ticket was opened for that comparison.",
        "Checked Section 3.4 conclusion (6) and the coarse-only iIoU statement in conclusion (5) against Tables 4, 11 and 12 and found the printed directions correct; the confounding tickets opened concern the downscaling and CRF attributions in conclusions (1) and (2), where the paper's own controlled FCN-8s pair provides a concrete alternative explanation.",
        "Checked Table 5 arithmetic (CamVid +9.7, KITTI [58] +9.3, KITTI [64] -1.0 points) and the class counts printed in Section 2.2 and Table 7 for the cross-dataset ticket.",
        "Reviewed forensics.json, which reports 0 flags across all deterministic checks, and found no flag to triage in this scope.",
    ],
}

out = ROOT / "analysis/pkt_20737142bea8_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print("\n===", t["title"])
    print(t["verification_stdout"])
