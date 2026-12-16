import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_83994fa92b8e/data/papers/arxiv_1611_05431_4093f25d17")
paper = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")

def anchor(quote, location, kind):
    assert quote in paper, f"QUOTE NOT FOUND: {quote[:120]!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

script1 = """resnext_320_top1 = 19.1
resnext_320_top5 = 4.4
resnext_224_top1 = 20.4
resnext_224_top5 = 5.3
inception_resnet_v2_299_top1 = 19.9
inception_resnet_v2_299_top5 = 4.9
resnet200_320_top1 = 20.1
area_320 = 320 * 320
area_299 = 299 * 299
print(f"area_ratio_320_over_299={area_320 / area_299:.4f}")
print(f"area_pct_larger={(area_320 / area_299 - 1) * 100:.1f}%")
print(f"large_crop_top1_gap_vs_inception_resnet_v2={inception_resnet_v2_299_top1 - resnext_320_top1:.1f} points (299 vs 320 crops)")
print(f"resnext_224_top1_minus_inception_resnet_v2_299={resnext_224_top1 - inception_resnet_v2_299_top1:.1f} points")
print(f"resnext_224_to_320_top1_gain={resnext_224_top1 - resnext_320_top1:.1f} points")
print(f"matched_320_top1_gap_vs_resnet200={resnet200_320_top1 - resnext_320_top1:.1f} points")
"""

script2 = """total_classes = 5000
classes_with_val_images = 1000
added_classes = 4000
resnet50_5kway_top1 = 45.5
resnext50_5kway_top1 = 42.3
resnet101_5kway_top1 = 42.4
resnext101_5kway_top1 = 40.1
print(f"classes_with_test_images={classes_with_val_images}/{total_classes}={classes_with_val_images / total_classes:.1%}")
print(f"classes_without_test_images={added_classes}/{total_classes}={added_classes / total_classes:.1%}")
print(f"gap_50layer_5kway_top1={resnet50_5kway_top1 - resnext50_5kway_top1:.1f} points")
print(f"gap_101layer_5kway_top1={resnet101_5kway_top1 - resnext101_5kway_top1:.1f} points")
"""

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    assert "open(" not in script and "read_text" not in script
    return r.stdout.strip("\n")

ticket1 = {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Table 5 favourable comparison mixes a 320x320 ResNeXt test crop with 299x299 Inception crops",
    "summary": "The text says the results compare favourably with Inception-v3/v4 and Inception-ResNet-v2, achieving 4.4% top-5 error, but that 4.4% (and 19.1% top-1) is at a 320x320 test crop while the Inception rows are at 299x299, placed in the same '320x320 / 299x299' column with no parameter or FLOPs column. The caption does disclose the different test sizes, so this is not a hidden-data claim; the flaw is that the headline comparison confounds architecture with a larger test picture and more test-time work. At its own 224x224 crop ResNeXt-101 (64x4d) is 20.4%/5.3%, worse than Inception-ResNet-v2 at 299x299 (19.9%/4.9%), so the favourable verdict over the Inception models rests on the larger, unmatched crop. The comparison with ResNet-200 at the same 320x320 crop (20.1%/4.8%) is matched and remains favourable; the flaw is specifically the unmatched Inception comparison presented as a state-of-the-art win.",
    "headline": "The winning score uses a bigger test picture than the rival scores it is compared with.",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        anchor(r"Our results compare favorably with ResNet, Inception-v3/v4, and Inception-ResNet-v2, achieving a single-crop top-5 error rate of 4.4%.",
               "Experiments on ImageNet-1K - Comparisons with state-of-the-art results", "text"),
        anchor(r"The test size of ResNet/ResNeXt is 224$\times$224 and 320$\times$320 as in \cite{He2016a} and of the Inception models is 299$\times$299.",
               "Table 5 caption", "table"),
        anchor(r"| ResNeXt-101 (64 \m 4d) | {20.4} | {5.3} | 19.1 | 4.4 |",
               "Table 5, ResNeXt-101 (64x4d) row", "table"),
        anchor(r"| Inception-ResNet-v2 \cite{Szegedy2016} | - | - | 19.9 | 4.9 |",
               "Table 5, Inception-ResNet-v2 row", "table"),
        anchor(r"| ResNet-200 \cite{He2016a} | 21.7 | 5.8 | 20.1 | 4.8 |",
               "Table 5, ResNet-200 row (matched 320x320 comparison)", "table"),
    ],
    "math_or_logic_trace": "320*320=102400 test pixels vs 299*299=89401, ratio 1.1454 (14.5% more pixels) for ResNeXt vs the Inception rows. The large-crop top-1 gap to the best Inception row is only 19.9-19.1=0.8 points despite the larger crop, and ResNeXt's own gain from enlarging its crop 224->320 is 20.4-19.1=1.3 points, showing crop size alone moves the score by an amount comparable to the claimed margin. At 224x224 ResNeXt (20.4) trails Inception-ResNet-v2 at 299 (19.9) by 0.5 points. Hence architecture and test-crop size are confounded for the Inception comparison; no matched-crop Inception row is provided. By contrast ResNet-200 at 320 gives a matched 20.1-19.1=1.0 point gap, so only part of the state-of-the-art claim is like-for-like.",
    "verification_script": script1,
    "verification_stdout": run(script1),
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "high",
    "title": "ImageNet-5K results are measured only on pictures from the original 1000 classes, never the added 4000 classes",
    "summary": "Models are trained on a 5000-class set (the original 1000 classes plus 4000 more), but Table 6, captioned as error on ImageNet-5K, reports errors only on the original ImageNet-1K validation set. The authors disclose that there is no official split and that they chose this validation set, and the internal ResNet-vs-ResNeXt gaps on those 1000 classes are arithmetically correct (3.2 points at 50 layers, 2.3 points at 101 layers in 5K-way top-1). The flaw is one of scope: no test picture from any of the added 4000 classes is ever scored, so accuracy or the size of the ResNeXt advantage on 80% of the 5000 classes is unmeasured, even though the broader text presents this as evaluating on the larger ImageNet-5K set and demonstrating stronger representational power there. The 5K-way scoring does penalise predictions into the other 4000 classes for these 1000-class pictures, but it cannot measure recognition of pictures that actually belong to those 4000 classes.",
    "headline": "Four out of five classes in the big test have no test pictures at all.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor(r"The 5000 categories consist of the original ImageNet-1K categories and additional 4000 categories that have the largest number of images in the full ImageNet set.",
               "Experiments on ImageNet-5K", "text"),
        anchor(r"There is no official train/val split available, so we opt to evaluate on the original ImageNet-1K validation set.",
               "Experiments on ImageNet-5K", "text"),
        anchor(r"On this 1K-class val set, the models can be evaluated as a 5K-way classification task (all labels predicted to be the other 4K classes are automatically erroneous) or as a 1K-way classification task (softmax is applied only on the 1K classes) at test time.",
               "Experiments on ImageNet-5K", "text"),
        anchor(r"### table_6: Error (%) on ImageNet-5K. The models are trained on ImageNet-5K and tested on the ImageNet-1K val set, treated as a 5K-way classification task or a 1K-way classification task at test time.",
               "Table 6 caption", "table"),
        anchor(r"| ResNeXt-50 | 32 \m 4d | 42.3 | 16.8 | 24.4 | 6.6 |",
               "Table 6, ResNeXt-50 row", "table"),
    ],
    "math_or_logic_trace": "Test pictures come only from the original 1000 classes out of 5000 training classes: 1000/5000=20.0% of classes have any test images and 4000/5000=80.0% have none, by the authors' own description of the set and of the chosen validation set. The stated 5K-way gaps are correct arithmetic on that subset (45.5-42.3=3.2 points; 42.4-40.1=2.3 points), so this is not an arithmetic error. Logically, an error rate measured exclusively on 1000-class pictures estimates performance on those 1000 classes (with extra-class false predictions penalised); it provides no estimate of top-1/top-5 error, or of the ResNeXt-ResNet gap, for pictures from the other 4000 classes. Generalising the Table 6 result to 'ImageNet-5K' performance therefore exceeds the measured population.",
    "verification_script": script2,
    "verification_stdout": run(script2),
    "related_flag_ids": [],
}

submission = {
    "ticket_decisions": [],
    "new_meta_tickets": [ticket1, ticket2],
    "notes": "No visible R1 tickets in this scope (0 total), so ticket_decisions is empty. Independently checked Table 5 and Table 6 arithmetic: all stated gaps are correct (e.g. 45.5-42.3=3.2 and 42.4-40.1=2.3 points in Table 6; 19.1/4.4 is the lowest large-crop row in Table 5) and forensics reports 0 flags, so no arithmetic-error ticket is proposed. The two new tickets concern comparison scope that the R1 round missed - the unmatched 320 vs 299 test crops in Table 5 and the absence of test images from 4000 of the 5000 classes in Table 6 - and both explicitly credit the disclosures in the table caption and text rather than alleging hidden data.",
}

out = ROOT / "analysis/pkt_523d27f2345e_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out)
print("--- ticket1 stdout ---")
print(ticket1["verification_stdout"])
print("--- ticket2 stdout ---")
print(ticket2["verification_stdout"])
