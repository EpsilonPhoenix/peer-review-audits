import json
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_0d8c976eb30b/data/papers/arxiv_2004_08955_0656a87698")
LATEX = ROOT / "raw/latex"

def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")

def between(rel, start, end):
    text = read(rel)
    i = text.index(start)
    j = text.index(end, i) + len(end)
    return text[i:j]

# ---------- Ticket 1 anchors ----------
t1a = between("raw/latex/eccv2020kit/tables/img_cls_sota.tex",
              "ResNeSt-101(\\TextRed{\\small ours})", "\\best 83.0 \\\\")
t1b = between("raw/latex/eccv2020kit/tables/img_cls_sota.tex",
              "EfficientNet-B4~\\cite{efficientnet}", "83.0 \\\\")
t1c = between("raw/latex/eccv2020kit/tables/tabstract_tab.tex",
              "3.4328,82.832,101", "3.4328,82.832,101")
t1d = between("raw/latex/eccv2020kit/tables/tabstract_tab.tex",
              "xlabel={avg latency (ms)},", "xlabel={avg latency (ms)},")

script1 = '''# ResNeSt-101: Figure 1 plotted point vs Table 2 (image-classification
# state-of-the-art table). Numbers hardcoded from the paper:
# Figure 1 data give (avg latency ms, acc %); Table 2 gives (img/sec, acc %).
pairs = [
    # model, figure latency (ms), figure acc, table img/sec, table acc
    ("ResNeSt-101",     3.4328, 82.832, 291.3, 83.0),
    ("ResNeSt-200",     9.496,  83.9,   105.3, 83.9),
    ("ResNeSt-269",     19.5,   84.54,   51.2, 84.5),
    ("EfficientNet-B4", 6.697,  83.0,   149.3, 83.0),
    ("EfficientNet-B5", 11.86,  83.7,    84.3, 83.7),
    ("EfficientNet-B7", 28.64,  84.4,    34.9, 84.4),
]
for name, lat_ms, fig_acc, tab_thru, tab_acc in pairs:
    fig_thru = 1000.0 / lat_ms
    thru_gap = fig_thru - tab_thru
    acc_gap = tab_acc - fig_acc
    rounds_match = round(fig_acc, 1) == tab_acc
    print(f"{name}: 1000/{lat_ms} = {fig_thru:.2f} img/sec "
          f"(table {tab_thru}, gap {thru_gap:+.2f}); "
          f"round(figure acc {fig_acc},1)={round(fig_acc,1)} vs table {tab_acc} "
          f"(gap {acc_gap:+.3f} pp, rounds_match={rounds_match})")
print("ResNeSt-101 gap 0.168 pp exceeds the 0.05 pp maximum from rounding "
      "to one decimal place, unlike the other five models.")
'''

# ---------- Ticket 2 anchors ----------
t2a = between("raw/latex/eccv2020kit/results.tex",
              "ResNeSt101 exhibits even better improvement of 4.03\\%/3.14\\%",
              "ResNeSt101 exhibits even better improvement of 4.03\\%/3.14\\%")
t2b = between("raw/latex/eccv2020kit/tables/instance_segmentation.tex",
              "ResNet101~\\cite{wu2019detectron2} & 41.78", "41.78  & 37.51")
t2c = between("raw/latex/eccv2020kit/tables/instance_segmentation.tex",
              "ResNeSt101 (\\TextRed{\\small ours}) & \\best 45.75", "\\best 45.75 & \\best 40.65")

script2 = '''# Instance segmentation (Table 4): recompute every gain stated in the
# accompanying text from the table's box/mask mAP values (hardcoded).
# Each table value is given to two decimals, so a stated gain can differ
# from the difference of the rounded values by at most 0.01 (rounding).
rows = [
    # label, ours, baseline, stated gain
    ("Mask-RCNN ResNeSt50 box",        42.81, 39.97, 2.85),
    ("Mask-RCNN ResNeSt50 mask",       38.14, 36.05, 2.09),
    ("Mask-RCNN ResNeSt101 box",       45.75, 41.78, 4.03),
    ("Mask-RCNN ResNeSt101 mask",      40.65, 37.51, 3.14),
    ("Cascade-Mask ResNeSt50 box",     46.19, 43.06, 3.13),
    ("Cascade-Mask ResNeSt50 mask",    39.55, 37.19, 2.36),
    ("Cascade-Mask ResNeSt101 box",    48.30, 44.79, 3.51),
    ("Cascade-Mask ResNeSt101 mask",   41.56, 38.52, 3.04),
]
for label, ours, base, stated in rows:
    diff = ours - base
    lo = (ours - 0.005) - (base + 0.005)
    hi = (ours + 0.005) - (base - 0.005)
    inside = lo - 1e-9 <= stated <= hi + 1e-9
    print(f"{label}: {ours} - {base} = {diff:.2f}; stated {stated}; "
          f"rounding-plausible range [{lo:.2f}, {hi:.2f}]; inside={inside}")
print("Only Mask-RCNN ResNeSt101 box (stated 4.03) lies outside its "
      "rounding range [3.96, 3.98]; the overstatement is 0.06 points.")
'''

# ---------- Ticket 3 anchors ----------
t3a = between("raw/latex/eccv2020kit/results.tex",
              "Table~\\ref{tab:ade20k} shows the resulting pixel accuracy (pixAcc) and mean intersection-of-union (mIoU).",
              "Table~\\ref{tab:ade20k} shows the resulting pixel accuracy (pixAcc) and mean intersection-of-union (mIoU).")
t3b = between("raw/latex/eccv2020kit/tables/semantic_segmentation.tex",
              "\\caption{Semantic segmentation results on validation set of Citscapes.",
              "\\label{tab:ade20k}")
t3c = between("raw/latex/eccv2020kit/tables/semantic_segmentation.tex",
              "\\caption{Semantic segmentation results on validation set of: ADE20K.",
              "\\caption{Semantic segmentation results on validation set of: ADE20K.")
t3d = between("raw/latex/eccv2020kit/results.tex",
              "We report our detection result on MS-COCO\\cite{lin2014microsoft} in Table~\\ref{tab:mscoco_det}.",
              "We report our detection result on MS-COCO\\cite{lin2014microsoft} in Table~\\ref{tab:mscoco_det}.")
t3e = between("raw/latex/eccv2020kit/tables/object_detection.tex",
              "\\caption{Object detection results on the MS-COCO validation set.",
              "\\label{tab:mscoco_det}")
t3f = between("raw/latex/eccv2020kit/appendix.tex",
              "\\caption{Instance Segmentation results on the MS-COCO test-dev set.",
              "\\label{tab:mscoco_det}")

script3 = '''# Cross-reference audit (hardcoded label placement in document order).
# LaTeX keeps the LAST definition when one label is reused, and a
# reference resolves to the table carrying that label.
semantic_tables = [
    # (label attached, caption dataset, reported columns)
    (None,          "ADE20K",     ["pixAcc", "mIoU"]),
    ("tab:ade20k",  "Citscapes",  ["mIoU"]),
]
ade_ref_target = [t for t in semantic_tables if t[0] == "tab:ade20k"][0]
print("ADE20K paragraph cites the ADE20K label and promises pixAcc + mIoU.")
print(f"  Label is attached to: dataset={ade_ref_target[1]}, columns={ade_ref_target[2]}")
print(f"  MISMATCH: cited table is the {ade_ref_target[1]} table (mIoU only), "
      "not the ADE20K table (pixAcc + mIoU), which carries no label.")

det_labels_in_order = [
    ("tab:mscoco_det", "MS-COCO validation object detection"),
    ("tab:mscoco_det", "MS-COCO test-dev object detection (appendix)"),
    ("tab:mscoco_det", "MS-COCO test-dev instance segmentation (appendix)"),
]
resolved = {}
for lab, caption in det_labels_in_order:
    resolved[lab] = caption  # last definition wins
print("Detection label reused for three different tables; last definition wins:")
for lab, caption in det_labels_in_order:
    intended = caption
    target = resolved[lab]
    print(f"  intended: {intended!r} -> resolves to: {target!r}  match={intended == target}")
print("Only the last of the three intended tables is actually reached.")
'''

submission = {
    "new_tickets": [
        {
            "violation_type": "code_table_mismatch",
            "severity": "medium",
            "title": "ResNeSt-101 accuracy differs between Figure 1 and Table 2 at the same speed",
            "headline": "ResNeSt-101's headline ImageNet accuracy is listed differently in the main table and the accuracy-latency chart.",
            "impact_tier": "major",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "summary": (
                "Table 2 lists ResNeSt-101 at 83.0% top-1 accuracy, crop 256 and 291.3 images per second, "
                "level on accuracy with EfficientNet-B4 while running about twice as fast. The Figure 1 point "
                "for ResNeSt-101 has the same speed (3.4328 ms per image, which is 291.3 images per second) "
                "but an accuracy of 82.832%, which rounds to 82.8%, not 83.0%. For the five other models that "
                "appear in both displays, the chart accuracy rounds exactly to the table accuracy, so the "
                "ResNeSt-101 gap of about 0.17 points is not a rounding difference. On the chart values, "
                "ResNeSt-101 trails EfficientNet-B4 slightly on accuracy instead of tying it, although it "
                "remains much faster, and the broader speed-accuracy advantage is still supported by the "
                "ResNeSt-200 and ResNeSt-269 rows."
            ),
            "anchors": [
                {
                    "exact_quote": t1a,
                    "location": "Table 2, ResNeSt-101 row (ImageNet classification state-of-the-art table)",
                    "source_kind": "table",
                    "file_path": "raw/latex/eccv2020kit/tables/img_cls_sota.tex",
                },
                {
                    "exact_quote": t1b,
                    "location": "Table 2, EfficientNet-B4 row",
                    "source_kind": "table",
                    "file_path": "raw/latex/eccv2020kit/tables/img_cls_sota.tex",
                },
                {
                    "exact_quote": t1c,
                    "location": "Figure 1 plotted data, ResNeSt-101 point (latency in ms, accuracy %, model)",
                    "source_kind": "text",
                    "file_path": "raw/latex/eccv2020kit/tables/tabstract_tab.tex",
                },
                {
                    "exact_quote": t1d,
                    "location": "Figure 1, horizontal axis label",
                    "source_kind": "text",
                    "file_path": "raw/latex/eccv2020kit/tables/tabstract_tab.tex",
                },
            ],
            "math_or_logic_trace": (
                "Throughput in images/sec equals 1000 divided by latency in ms. For ResNeSt-101, "
                "1000/3.4328 = 291.34, matching Table 2's 291.3 images/sec, yet round(82.832, 1) = 82.8, "
                "not Table 2's 83.0; the 0.168-point gap exceeds the 0.05-point maximum possible from "
                "one-decimal rounding. The remaining overlapping models pair up within rounding: "
                "ResNeSt-200 (1000/9.496 = 105.3 images/sec, 83.9 vs 83.9), ResNeSt-269 "
                "(1000/19.5 = 51.3 vs 51.2, round(84.54,1) = 84.5), EfficientNet-B4 (149.3, 83.0), "
                "EfficientNet-B5 (84.3, 83.7) and EfficientNet-B7 (34.9, 84.4). Five of six pairings "
                "match, identifying a single shared measurement series with one inconsistent accuracy."
            ),
            "verification_script": script1,
            "related_flag_ids": [],
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "Mask R-CNN ResNeSt-101 box gain overstated by 0.06 points",
            "headline": "One reported instance-segmentation improvement is 0.06 points higher than the table values support.",
            "impact_tier": "minor",
            "claim_ids": ["C4"],
            "direction": "weakens",
            "summary": (
                "The text describing Table 4 says that, for Mask R-CNN, the ResNeSt-101 backbone improves "
                "box mAP over the ResNet-101 baseline by 4.03 points. Table 4 itself gives 45.75 for "
                "ResNeSt-101 and 41.78 for the baseline, a difference of 3.97 points. Allowing each "
                "two-decimal table value its full rounding range, the true difference must lie between "
                "3.96 and 3.98, so 4.03 cannot be reached by rounding. The other seven gains quoted in "
                "the same paragraph agree with the table within rounding, and the ranking of models is "
                "unchanged; only this one gain is overstated, by 0.06 points."
            ),
            "anchors": [
                {
                    "exact_quote": t2a,
                    "location": "Section 6.2, paragraph reporting Mask R-CNN gains from Table 4",
                    "source_kind": "text",
                    "file_path": "raw/latex/eccv2020kit/results.tex",
                },
                {
                    "exact_quote": t2b,
                    "location": "Table 4, Mask R-CNN ResNet101 baseline row (box and mask mAP)",
                    "source_kind": "table",
                    "file_path": "raw/latex/eccv2020kit/tables/instance_segmentation.tex",
                },
                {
                    "exact_quote": t2c,
                    "location": "Table 4, Mask R-CNN ResNeSt101 row (box and mask mAP)",
                    "source_kind": "table",
                    "file_path": "raw/latex/eccv2020kit/tables/instance_segmentation.tex",
                },
            ],
            "math_or_logic_trace": (
                "45.75 - 41.78 = 3.97, not the stated 4.03. With two-decimal rounding, ResNeSt-101 lies in "
                "[45.745, 45.755) and the baseline in [41.775, 41.785), so their difference lies in "
                "(3.96, 3.98]; 4.03 is outside this interval by 0.05-0.07. The script recomputes all "
                "eight quoted gains: the other seven (including ResNeSt-50 box, 42.81 - 39.97 = 2.84 vs "
                "stated 2.85, whose rounding range reaches 2.85) are rounding-compatible, isolating "
                "this single arithmetic error."
            ),
            "verification_script": script2,
            "related_flag_ids": [],
        },
        {
            "violation_type": "other",
            "severity": "low",
            "title": "Citations for the ADE20K and COCO detection tables point to the wrong tables",
            "headline": "Two transfer-learning citations send readers to the wrong tables.",
            "impact_tier": "minor",
            "claim_ids": ["C4"],
            "direction": "neutral",
            "summary": (
                "The ADE20K paragraph cites the table intended for ADE20K and says it shows pixel accuracy "
                "and mean intersection-over-union, but that citation label is attached to the following "
                "Cityscapes table, which reports only mean intersection-over-union; the ADE20K table with "
                "the pixel-accuracy column (and the quoted 82.07% pixel accuracy and 46.91% score) is the "
                "preceding table. Separately, one citation label is reused for three different COCO tables: "
                "the validation-set detection table, the appendix test-dev detection table and the appendix "
                "test-dev instance-segmentation table. Citations meant for the first two therefore resolve "
                "to the last of the three. The numbers inside the tables are themselves consistent with the "
                "text, so this misdirects readers rather than changing any result."
            ),
            "anchors": [
                {
                    "exact_quote": t3a,
                    "location": "Section 6.3, ADE20K paragraph citing its results table",
                    "source_kind": "text",
                    "file_path": "raw/latex/eccv2020kit/results.tex",
                },
                {
                    "exact_quote": t3b,
                    "location": "Cityscapes semantic-segmentation table caption and its label",
                    "source_kind": "table",
                    "file_path": "raw/latex/eccv2020kit/tables/semantic_segmentation.tex",
                },
                {
                    "exact_quote": t3c,
                    "location": "ADE20K semantic-segmentation table caption (preceding table)",
                    "source_kind": "table",
                    "file_path": "raw/latex/eccv2020kit/tables/semantic_segmentation.tex",
                },
                {
                    "exact_quote": t3d,
                    "location": "Section 6.1, opening sentence citing the COCO detection results table",
                    "source_kind": "text",
                    "file_path": "raw/latex/eccv2020kit/results.tex",
                },
                {
                    "exact_quote": t3e,
                    "location": "COCO validation object-detection table caption and its label",
                    "source_kind": "table",
                    "file_path": "raw/latex/eccv2020kit/tables/object_detection.tex",
                },
                {
                    "exact_quote": t3f,
                    "location": "Appendix COCO test-dev instance-segmentation table caption and its label (last reuse of the same label)",
                    "source_kind": "table",
                    "file_path": "raw/latex/eccv2020kit/appendix.tex",
                },
            ],
            "math_or_logic_trace": (
                "In document order the semantic-segmentation tables are: (1) ADE20K table with pixAcc and "
                "mIoU columns and no citation label, then (2) Cityscapes table with mIoU only, carrying the "
                "ADE20K label. A reference to that label therefore lands on table (2), contradicting the "
                "sentence that promises pixAcc and mIoU. For detection, the identical label is attached in "
                "order to the validation detection table, the test-dev detection table and the test-dev "
                "instance-segmentation table; when a label is defined more than once, the last definition "
                "is the one references resolve to, so citations intended for the first two tables land on "
                "the third (Table 9 in the rendered numbering, in place of Tables 3 and 8). The script "
                "replays this label resolution and prints each intended-versus-actual target."
            ),
            "verification_script": script3,
            "related_flag_ids": [],
        },
    ],
    "checks_performed": [
        "Recomputed all eight instance-segmentation gains quoted in Section 6.2 from Table 4 box/mask mAP values, including two-decimal rounding bounds for each gain.",
        "Recomputed the object-detection improvements in Section 6.1 from Table 3 (gains of 3.08, 3.35, 2.89 and 3.47 points, consistent with 'around 3%') and verified ResNeSt-50 exceeds the retrained ResNet-101 baseline in both detectors.",
        "Paired every model appearing in both Figure 1 and Table 2 (ResNeSt-101/200/269 and EfficientNet-B4/B5/B7), converting Figure 1 latency to throughput via 1000/latency and comparing accuracies after one-decimal rounding.",
        "Verified the Conclusion/Figure 1 claim of 32% lower latency for ResNeSt-269 versus EfficientNet-B7: (28.64-19.5)/28.64 = 31.9% from Figure 1 data and (1-34.9/51.2) = 31.8% from Table 2 throughput, with higher accuracy in both displays.",
        "Checked the ablation arithmetic in Table 1 and Section 5.2: ResNetD-50 78.31 to 79.15 with mixup (+0.84), +0.26 for AutoAugment to 79.41, ResNeSt-50-fast 80.64 and ResNeSt-50 81.13; radix rows increase monotonically from 0s to 4s as stated.",
        "Checked semantic-segmentation prose against Tables 5 and 6: Cityscapes gains of about 1 point, ADE20K ResNeSt-101 at 82.07% pixel accuracy and 46.91 mIoU, and the roughly 1-point margin over the best prior ADE20K row (45.90).",
        "Audited every table citation label in document order, finding the ADE20K label attached to the Cityscapes table and one detection label reused for three distinct COCO tables; all other labels are unique and correctly placed.",
        "Triaged the deterministic forensics report (statcheck, GRIM, table math, sample drift, p-density, retractions, prompt injection, seeded RNG, matrix semantics): zero flags, consistent with a benchmark paper reporting no p-values or inferential statistics to recompute.",
        "Checked Split-Attention equations (global-average squeeze, softmax weights for radix above 1 and sigmoid weight for radix 1, weighted fusion, label-smoothing loss) for algebraic errors; none found.",
    ],
}

out = ROOT / "analysis/pkt_9b5fed69ab1f_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
for i, t in enumerate(submission["new_tickets"]):
    print(f"ticket {i+1}: {len(t['anchors'])} anchors; script {len(t['verification_script'])} chars")
    for a in t["anchors"]:
        print("  quote preview:", a["exact_quote"][:110].replace("\n", " "))
