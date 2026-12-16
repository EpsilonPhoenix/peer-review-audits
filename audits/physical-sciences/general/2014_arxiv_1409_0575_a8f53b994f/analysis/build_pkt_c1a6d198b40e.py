import json, subprocess, sys, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_2e8806b1bdff/data/papers/arxiv_1409_0575_a8f53b994f")
paper = (root/"parsed/paper.md").read_text()
def q(s):
    assert paper.count(s) >= 1, s
    return s
def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p.stdout.rstrip("\n")

script1 = """# Paper numbers: text validation images 20121, detection table 21121, PASCAL validation images 5823,
# ILSVRC validation boxes 55501, test images 40152; paper describes a 33%/67% validation/test split.
text_val = 20121
table_val = 21121
pascal_val = 5823
ilsvrc_val_boxes = 55501
test_images = 40152
print(f"difference_table_minus_text={table_val-text_val}")
print(f"text_validation_share_percent={100*text_val/(text_val+test_images):.2f}")
print(f"table_validation_share_percent={100*table_val/(table_val+test_images):.2f}")
print(f"text_ratio_to_pascal={text_val/pascal_val:.2f}")
print(f"table_ratio_to_pascal={table_val/pascal_val:.2f}")
print(f"boxes_per_validation_image_text={ilsvrc_val_boxes/text_val:.2f}")
print(f"boxes_per_validation_image_table={ilsvrc_val_boxes/table_val:.2f}")
"""

script2 = """# Paper numbers: COCO 2.5 million instances in 91 categories; ILSVRC detection 478807 training boxes
# in 200 categories, with per-category range (502-1008-74517), so the median per category is 1008.
coco_instances = 2500000
coco_categories = 91
ilsvrc_train_boxes = 478807
ilsvrc_categories = 200
ilsvrc_median_per_category = 1008
coco_mean = coco_instances / coco_categories
ilsvrc_mean = ilsvrc_train_boxes / ilsvrc_categories
print(f"coco_instances_per_category={coco_mean:.2f}")
print(f"ilsvrc_mean_instances_per_category={ilsvrc_mean:.2f}")
print(f"ilsvrc_median_instances_per_category={ilsvrc_median_per_category}")
print(f"ratio_using_about_1000={coco_mean/1000:.2f}")
print(f"ratio_using_mean={coco_mean/ilsvrc_mean:.2f}")
"""

script3 = """# Paper numbers: one passage gives average object area as 17.0% for ILSVRC and 20.7% for PASCAL VOC.
# A table caption gives 24.1% across the 20 PASCAL VOC categories and 20.3% across the 20 corresponding
# ILSVRC-DET categories.
ilsvrc_full = 17.0
pascal_full = 20.7
pascal_matched20 = 24.1
ilsvrc_matched20 = 20.3
print(f"pascal_difference_percentage_points={pascal_matched20-pascal_full:.2f}")
print(f"ilsvrc_difference_percentage_points={ilsvrc_matched20-ilsvrc_full:.2f}")
print(f"pascal_matched20_minus_ilsvrc_matched20={pascal_matched20-ilsvrc_matched20:.2f}")
print(f"pascal_full_minus_ilsvrc_full={pascal_full-ilsvrc_full:.2f}")
"""

script4 = """# Paper numbers: 5 annotation errors found in 1500 manually checked ILSVRC test images.
# Clopper-Pearson 95% interval for the error count proportion, converted to precision.
from scipy.stats import beta
errors = 5
n = 1500
sample_precision = 100 * (n - errors) / n
error_low = 100 * beta.ppf(0.025, errors, n - errors + 1)
error_high = 100 * beta.ppf(0.975, errors + 1, n - errors)
print(f"sample_precision_percent={sample_precision:.2f}")
print(f"error_95ci_percent=({error_low:.2f}, {error_high:.2f})")
print(f"precision_95ci_percent=({100-error_high:.2f}, {100-error_low:.2f})")
"""

tickets = [
  {
    "violation_type": "sample_size_drift",
    "severity": "medium",
    "title": "Detection validation image count is 20,121 in the text but 21,121 in the statistics table",
    "headline": "Detection validation count differs by 1,000 images between the text and the table",
    "impact_tier": "minor",
    "claim_ids": [],
    "direction": "weakens",
    "summary": "The text says the ILSVRC detection validation set has 20,121 images, calls that 3.5 times the 5,823 PASCAL validation images, and gives 2.8 annotated objects per validation image. The detection statistics table instead lists 21,121 validation images for both 2013 and 2014. The text count reproduces the stated rounded ratios, while the table count would give 3.63 times PASCAL and only 2.63 boxes per validation image. The table count also conflicts with the stated 33% validation share of the validation-plus-test images. One of the two counts is wrong, although the broad conclusion that ILSVRC detection validation data are much larger than PASCAL does not change.",
    "anchors": [
      {"exact_quote": q("$3.5$ times more validation images (20,121 vs 5823)"), "location": "Object detection dataset statistics", "source_kind": "text"},
      {"exact_quote": q("| (438-660-73799)} | \\parbox[t]{0.9in}{ 21121 |"), "location": "Detection statistics table, ILSVRC2013 row", "source_kind": "table"},
      {"exact_quote": q("| (502-1008-74517)} | \\parbox[t]{0.9in}{ 21121 |"), "location": "Detection statistics table, ILSVRC2014 row", "source_kind": "table"},
      {"exact_quote": q("Images were randomly split, with $33%$ going into the validation set and $67%$ into the test set."), "location": "Collecting images for the object detection dataset", "source_kind": "text"},
    ],
    "math_or_logic_trace": "Table minus text = 21121-20121 = 1000. With 40152 test images, the text count is 33.38% of validation+test (matching the stated 33%), while the table count is 34.47%. Ratios to 5823 PASCAL validation images are 3.46 for the text count versus 3.63 for the table count. With 55501 validation boxes, boxes per validation image are 2.76 for the text count versus 2.63 for the table count; the paper states 2.8. Thus the text count is internally consistent with the surrounding rounded claims and the table count is not.",
    "verification_script": script1,
    "verification_stdout": run(script1),
    "related_flag_ids": [],
  },
  {
    "violation_type": "table_arithmetic_error",
    "severity": "medium",
    "title": "COCO comparison uses the median ILSVRC boxes-per-category figure where an average is implied",
    "headline": "The COCO comparison makes ILSVRC look more than twice as empty per category as its own totals show",
    "impact_tier": "minor",
    "claim_ids": [],
    "direction": "weakens",
    "summary": "The related-work paragraph says COCO has 27K instances per category on average compared with about 1K in ILSVRC object detection. About 1K matches the median ILSVRC training boxes per category in the detection statistics table (1008 in the range 502-1008-74517), not the mean. Dividing the table total of 478,807 training boxes by 200 categories gives a mean of about 2,394 per category. Using the mean, COCO's roughly 27,473 instances per category (2.5 million over 91 categories) are about 11.5 times ILSVRC, not the roughly 27 times implied by comparing 27K with about 1K. COCO still has more instances per category, but the size of the gap is overstated by more than a factor of two.",
    "anchors": [
      {"exact_quote": q("It has fewer object categories than ILSVRC (91 in COCO versus 200 in ILSVRC object detection) but more instances per category (27K on average compared to about 1K in ILSVRC object detection)."), "location": "Related work", "source_kind": "text"},
      {"exact_quote": q("| 42945-64614-70626 neg)} | \\parbox[t]{1in}{ 478807 |"), "location": "Detection statistics table, ILSVRC2014 row", "source_kind": "table"},
      {"exact_quote": q("| (502-1008-74517)} | \\parbox[t]{0.9in}{ 21121 |"), "location": "Detection statistics table, ILSVRC2014 row", "source_kind": "table"},
    ],
    "math_or_logic_trace": "COCO mean = 2,500,000/91 = 27,472.53 per category. ILSVRC mean = 478,807/200 = 2,394.035 training boxes per category (2394.03 as printed by the script). The table range (502-1008-74517) is explicitly minimum-median-maximum, so 1008 is the median ('typical' class), not the mean. Ratio with about 1000 is 27.47; ratio with the mean is 11.48. The sentence compares a COCO average with an ILSVRC figure that matches its median, inflating the ratio by about 2.4-fold.",
    "verification_script": script2,
    "verification_stdout": run(script2),
    "related_flag_ids": [],
  },
  {
    "violation_type": "other",
    "severity": "low",
    "title": "Two different average object sizes are reported without identifying the different averaging bases",
    "headline": "Two different average object sizes are given without explaining they are averaged differently",
    "impact_tier": "minor",
    "claim_ids": [],
    "direction": "weakens",
    "summary": "One passage says the average object takes up 17.0% of the image area in ILSVRC and 20.7% in PASCAL VOC. A table caption elsewhere says average object scale is 24.1% across the 20 PASCAL VOC categories and 20.3% across the 20 corresponding ILSVRC-DET categories. The PASCAL figures differ by 3.4 percentage points even though PASCAL has only those same 20 categories, so the two statements cannot be the same kind of average; the ILSVRC figures differ by 3.3 points, with the second explicitly restricted to 20 matched categories rather than all 200 detection categories. The paper never labels which figure averages over individual objects and which averages over category means, or which ILSVRC scope is used, leaving apparently conflicting 'average object' sizes. The direction of the comparison (ILSVRC objects smaller) is the same under both pairs, so the main scale conclusion is unaffected.",
    "anchors": [
      {"exact_quote": q("The average object in ILSVRC takes up $17.0%$ of the image area and in PASCAL VOC takes up $20.7%$"), "location": "Object detection dataset statistics", "source_kind": "text"},
      {"exact_quote": q("The average object scale is $24.1%$ across the 20 PASCAL VOC categories"), "location": "PASCAL-to-ILSVRC-DET correspondences table caption", "source_kind": "table"},
      {"exact_quote": q("and $20.3%$ across the 20 corresponding ILSVRC-DET categories."), "location": "PASCAL-to-ILSVRC-DET correspondences table caption", "source_kind": "table"},
    ],
    "math_or_logic_trace": "24.1-20.7 = 3.4 percentage points for PASCAL, whose full category set is the same 20 categories in both statements, proving a different weighting (per category versus per object) is involved but is not labelled. 20.3-17.0 = 3.3 percentage points for ILSVRC, where the second figure is explicitly over only the 20 corresponding DET categories while the surrounding passage compares the full 200-category detection set with PASCAL's 20. Both pairs still have ILSVRC below PASCAL (20.7>17.0 and 24.1>20.3), so this is a reporting ambiguity, not a reversed conclusion.",
    "verification_script": script3,
    "verification_stdout": run(script3),
    "related_flag_ids": [],
  },
  {
    "violation_type": "other",
    "severity": "low",
    "title": "Claimed 99.7% annotation precision is stated to a tenth of a percent from only five observed errors",
    "headline": "Five mistakes in 1,500 checks cannot pin label accuracy to a tenth of a percent",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": "The arithmetic for the checked sample is correct: 5 errors in 1,500 images give 99.67% correct labels, which rounds to 99.7%. But five events cannot estimate the true error rate to within a tenth of a percent; a standard 95% interval for the true precision from this sample alone is roughly 99.22% to 99.89%. The supporting ImageNet evaluation also sampled only mammal and vehicle subtrees. So 'about 99.7%' overstates how precisely the overall annotation accuracy is known, even though the sample still supports the weaker statement that precision is above 99%.",
    "anchors": [
      {"exact_quote": q("A total of 80 synsets were randomly sampled at every tree depth of"), "location": "Image classification dataset annotation, Empirical evaluation", "source_kind": "text"},
      {"exact_quote": q("the mammal and vehicle subtrees."), "location": "Image classification dataset annotation, Empirical evaluation", "source_kind": "text"},
      {"exact_quote": q("To verify, we manually checked 1500 ILSVRC2012-2014 image classification test set images"), "location": "Image classification dataset annotation, Empirical evaluation", "source_kind": "text"},
      {"exact_quote": q("We found 5 annotation errors, corresponding as expected to $99.7%$ precision."), "location": "Image classification dataset annotation, Empirical evaluation", "source_kind": "text"},
    ],
    "math_or_logic_trace": "Sample precision = (1500-5)/1500 = 99.67%, so the rounded 99.7% is arithmetically correct for the sample. Uncertainty: Clopper-Pearson 95% interval for 5 events in 1500 trials is an error rate of 0.11% to 0.78%, i.e. precision 99.22% to 99.89%. The interval width (about 0.67 percentage points) is far wider than the 0.1-point resolution implied by quoting 99.7% without an interval, and the separate 80-synset evaluation covered only the mammal and vehicle subtrees, not the full 1000-class range.",
    "verification_script": script4,
    "verification_stdout": run(script4),
    "related_flag_ids": [],
  },
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Recomputed the classification-dataset totals in the classification statistics table: 1,281,167 training + 50,000 validation + 100,000 test = 1,431,167 images for ILSVRC2012-14, matching the introduction total; the 'approximately 1.2 million' prose figure was checked against the table total.",
    "Recomputed the annotation-check arithmetic for claim C2: (1500-5)/1500 = 99.67%, which rounds to the stated 99.7% for the checked sample (uncertainty ticketed separately).",
    "Recomputed the detection-scale ratios in the text using the text's own validation count (200 vs 20 classes = 10x; 60,658 vs 5,717 = 10.6x; 478,807 vs 13,609 = 35.2x; 55,501 vs 15,787 = 3.5x; 55,501/20,121 = 2.76 boxes per image), and verified the 2013-to-2014 training-image increase 456,567-395,909 = 60,658 matches the stated addition of fully annotated images.",
    "Checked the PASCAL localization-difficulty comparison subset claims: ILSVRC matched subsets of 537, 843, 913, 562 and 250 classes are each more than ten times the 20 PASCAL classes, and the chance-localization (8.76%/8.74%/20.83%) and clutter (5.90/3.59) values match the appendix text.",
    "Checked the detection-evaluation threshold example (a 10x10 object inside a 20x20 box gives overlap 100/400 = 0.25) and the square-object crossover where wh/((w+10)(h+10)) falls below 0.5 at about 24 pixels, consistent with the stated approximately 25x25 pixels.",
    "Checked the detection-submission size arithmetic: 10 boxes x 200 classes x 40,152 test images = 80,304,000 detections, consistent with the stated order of 80M detections.",
    "Reviewed category-selection changes (639 synsets used in all five years; 321 changed in 2011; 90 dog-breed synsets replaced in 2012), the training-set source percentages (63%/24%/13%), the hierarchical detection-labelling algorithm, and the disclosed removal of 3.5% of difficult single-object-localization images; no additional numeric contradiction warranting a ticket was found in those items.",
  ],
}
out = root/"analysis/pkt_c1a6d198b40e_submission.json"
out.write_text(json.dumps(submission, indent=2))
print("wrote", out)
for t in tickets:
    print(t["title"])
    print(t["verification_stdout"])
