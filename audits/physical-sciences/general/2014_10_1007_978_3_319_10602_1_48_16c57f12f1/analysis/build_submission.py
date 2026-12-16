import json, subprocess, pathlib

root = pathlib.Path.cwd()
paper = (root / "parsed/paper.md").read_text()

def run_script(name):
    p = root / "analysis" / name
    out = subprocess.run(["/home/epsilon/Desktop/auto-peer-review/.venv/bin/python", str(p)], capture_output=True, text=True, check=True)
    return p.read_text(), out.stdout.rstrip("\n")

def anchor(quote, location):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": "text"}

s1, o1 = run_script("check_table1_drop.py")
s2, o2 = run_script("check_fig4_workers.py")
s3, o3 = run_script("check_worker_hours.py")

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Table 1 drop for COCO-trained model is 1.40-fold, not similar to nearly 2-fold",
        "summary": "Table 1 shows the PASCAL-trained detector averages 29.6 on PASCAL VOC 2012 and 16.9 on MS COCO, a ratio of 1.75. The COCO-trained detector averages 26.8 and 19.1, a ratio of only 1.40 and an absolute drop of 7.7 points versus 12.7 points for the first detector. Describing that second drop as similar to a nearly twofold drop overstates how much worse the COCO-trained detector does on MS COCO relative to PASCAL VOC. The direction of the finding, that MS COCO scores are lower, is unchanged.",
        "headline": "The second model's score drop is well short of nearly half",
        "impact_tier": "minor",
        "claim_ids": ["C4", "C5"],
        "direction": "weakens",
        "anchors": [
            anchor("factor of 2, suggesting that MS COCO does include more difficult (non-iconic)", "Bounding-box Detection, discussion of Table 1"),
            anchor("similar drop in performance for the model trained on MS COCO (DPMv5-C).", "Bounding-box Detection, discussion of Table 1"),
            anchor("The performance difference of the DPMv5-P models across the two datasets is 12.7 AP while the DPMv5-C models only have", "Bounding-box Detection, cross-dataset comparison after Table 1"),
            anchor("7.7 AP difference. Moreover, overall performance is much lower on MS COCO.", "Bounding-box Detection, cross-dataset comparison after Table 1"),
        ],
        "math_or_logic_trace": "Using the Table 1 averages reported in the paper (PASCAL-trained: 29.6 on PASCAL VOC 2012, 16.9 on MS COCO; COCO-trained: 26.8 on PASCAL VOC 2012, 19.1 on MS COCO): PASCAL-trained ratio = 29.6/16.9 = 1.751, absolute drop = 12.7, percent drop = 42.9%. COCO-trained ratio = 26.8/19.1 = 1.403, absolute drop = 7.7, percent drop = 28.7%. The COCO-trained ratio is 29.8% below 2.0 and its absolute drop is 39.4% smaller than the PASCAL-trained drop. So MS COCO scores are lower for both models, but the COCO-trained drop is not similar in magnitude to a nearly twofold drop.",
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Figure 4 caption and text disagree on worker aggregation and count",
        "summary": "The caption to Figure 4 describes the crowd-worker result as the majority vote of workers and says the combined result of 3 workers matches most experts. The annotation analysis in the text instead describes taking the union of 1 to 10 workers and says 5 workers matched most experts. Majority vote and union are different ways to combine workers and lead to different precision and recall trade-offs, so readers cannot tell which method and worker count Figure 4(a) actually shows. Because the paper used 5 workers, the text version supports that choice directly, while the caption implies 3 workers under a different rule would already suffice.",
        "headline": "Caption and text disagree on how many crowd workers matched the experts",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            anchor("and the majority vote of AMT workers", "Figure 4 caption, panel (a)"),
            anchor("Note that the aggregate of 3 workers has better or similar recall to most experts.", "Figure 4 caption, panel (a)"),
            anchor("results obtained by taking the union of one to ten AMT workers.", "Image Annotation, Annotation Performance Analysis"),
            anchor("Fig. 4(a) shows that 5 AMT", "Image Annotation, Annotation Performance Analysis"),
            anchor("workers, the same number as was used to collect our labels, achieves the same", "Image Annotation, Annotation Performance Analysis"),
            anchor("recall as most of the expert workers.", "Image Annotation, Annotation Performance Analysis"),
        ],
        "math_or_logic_trace": "Figure 4 caption: aggregation rule = majority vote, worker count reaching expert-level recall = 3. Annotation Performance Analysis text: aggregation rule = union of 1 to 10 workers, worker count reaching expert-level recall = 5. Both the rule (majority vote versus union) and the count (3 versus 5) differ for the same Figure 4(a) result, so the two descriptions cannot both be correct as stated.",
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Worker-hour total is inconsistent with stated segmentation workload",
        "summary": "The paper states category labeling took 17,751 worker hours, instance spotting took 8,417 worker hours, and segmenting 2,500,000 instances requires over 22 hours per 1,000 segmentations. Those figures imply over 55,000 hours for segmentation alone and over 81,168 hours in total, not the around 60,000 worker hours stated in the Discussion. If 60,000 is the total spent so far, at most about 1,537,818 segmentations fit after the first two stages, which conflicts with presenting 2.5 million instances as the segmented dataset; the paper also notes in Dataset Statistics that segmentation was still ongoing. Either the total hours, the segmentation rate or count, or the completed count is misreported. This affects reported cost and completion, not the Table 1 detection scores.",
        "headline": "Total work hours are too low for the stated amount of segmentation work",
        "impact_tier": "minor",
        "claim_ids": ["C1", "C3"],
        "direction": "weakens",
        "anchors": [
            anchor("This stage took 17,751 worker hours to complete.", "Image Annotation, Category Labeling"),
            anchor("completed by 5 workers for a total of 8,417 worker hours.", "Image Annotation, Instance Spotting"),
            anchor("Segmenting 2,500,000 object instances is an extremely time consuming task", "Image Annotation, Instance Segmentation"),
            anchor("requiring over 22 worker hours per 1,000 segmentations.", "Image Annotation, Instance Segmentation"),
            anchor("Utilizing around 60,000 worker hours,", "Discussion"),
            anchor("The completion of our final segmentation stage is still ongoing.", "Dataset Statistics"),
        ],
        "math_or_logic_trace": "Minimum segmentation hours = (2,500,000 / 1,000) x 22 = 55,000 hours (the paper says over 22 per 1,000, so this is a lower bound). Adding the two completed stages: 55,000 + 17,751 + 8,417 = 81,168 hours, which is 21,168 hours above the stated around-60,000 total. Conversely, fitting inside 60,000 hours after the first two stages allows (60,000 - 17,751 - 8,417) / 22 x 1,000 = 1,537,818 segmentations at most, well below 2,500,000. The stated rate, the 2,500,000 count, the stage hours, and the around-60,000 total cannot all describe completed segmentation work simultaneously.",
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed all four Table 1 row averages from the 20 per-category scores (computed 29.62, 26.81, 16.91 and 19.06 versus reported 29.6, 26.8, 16.9 and 19.1; all correct within rounding)",
        "Verified the Table 1 cross-dataset absolute differences from the reported averages (29.6-16.9=12.7 and 26.8-19.1=7.7) and the score ratios for both models",
        "Counted per-category wins in Table 1 on PASCAL VOC 2012 (COCO-trained model higher in 6 of 20 categories) and checked the named examples bus, tv and horse better, dog, cat and person worse",
        "Checked dataset split arithmetic (164,000 + 82,000 + 82,000 = 328,000) and the instances-per-image ratio (2,500,000/328,000=7.62 versus stated 7.7, a rounding-level difference not ticketed)",
        "Cross-checked all worker-hour figures across Category Labeling, Instance Spotting, Instance Segmentation and the Discussion total",
        "Cross-checked the Figure 4 caption against the Annotation Performance Analysis text on aggregation rule and worker count, and reviewed the disclosed liberal expert ground-truth definition",
        "Reviewed the deterministic forensics summary (no flags) and confirmed there are no extracted tables or replication files to audit beyond the paper text",
    ],
}

out = root / "analysis/pkt_3bb99f96c2c2_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n")
print(f"Wrote {out} with {len(tickets)} tickets")
