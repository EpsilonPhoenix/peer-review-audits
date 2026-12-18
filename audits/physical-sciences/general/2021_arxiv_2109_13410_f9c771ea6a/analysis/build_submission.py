import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_7c05efe0ffc7/data/papers/arxiv_2109_13410_f9c771ea6a")
script_a = (root/"analysis/verify_ticketA.py").read_text()
script_b = (root/"analysis/verify_ticketB.py").read_text()

stdout_a = """2D classes in per-class table: 17
3D classes after omitting Train, Bus, Sky, Rider from 19: 15
FCN 17-class mean: 54.0000 (reported 54.0)
PSPNet 17-class mean: 64.9118 (reported 64.9)
FCN common-15 mean (excluding Sky, Rider): 53.1667
PSPNet common-15 mean (excluding Sky, Rider): 64.2200
FCN drop from 17-class to common-15 mean: 0.8333
PSPNet drop from 17-class to common-15 mean: 0.6918"""

stdout_b = """majority frames: 51, minority frames: 49
confidence assigned by majority-only averaging: 0.9900
maximum all-frame averaged majority marginal: 0.5098
overstatement versus that maximum: 0.4802
unseen point frames: 0, assigned confidence: 1.0000"""

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

ticket_a = {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "2D-versus-3D semantic segmentation difficulty claim rests on non-comparable benchmark aggregates",
    "summary": "The paper concludes that 3D semantic segmentation is harder than 2D after comparing its 2D and 3D benchmark tables. Those averages are not like-for-like. The 2D average covers 17 classes (19 minus Train and Bus) on perspective images, including Sky and Rider, using ResNet-101 FCN and PSPNet with COCO-subset and ImageNet pretraining respectively. The 3D average covers only 15 classes because Sky and Rider are also dropped, is trained and evaluated only in static regions, and uses PointNet and PointNet++ reimplementations with no comparable pretraining described. Recomputing the printed 2D per-class scores on the shared 15 classes changes FCN from 54.0 to 53.2 and PSPNet from 64.9 to 64.2, so even the denominator differs. The 2D-3D gap could therefore reflect the class list, the static-only test population, the input representation, or unequal baselines rather than intrinsic difficulty of irregular point clouds. This weakens the difficulty claim; it does not by itself overturn the dataset or the within-2D ranking.",
    "headline": "The claim that 3D segmentation is harder compares averages over different class lists, scenes, and models.",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
        anchor("Our results show that 3D semantic segmentation is harder than 2D semantic segmentation.", "Discussion under Semantic Scene Understanding"),
        anchor(r"comparing \tabref{tab:benchmark_2d_semantic} and \tabref{tab:benchmark_3d_semantic} shows that the 3D semantic segmentation baselines", "3D Semantic Segmentation benchmark description"),
        anchor(r"we omit two classes, ``Train'' and ``Bus'' during evaluation since these two classes are rarely observed in the test region", "Appendix, Benchmark of 2D Semantic Segmentation, Evaluation Metrics"),
        anchor(r"Note that there is no ``Sky'' point in 3D, thus it is also discarded. Moreover, since we train and evaluate only in static regions, we ignore ``Rider'' as it only appears as a dynamic object.", "Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric"),
        anchor("The model is pre-trained on a subset of the Microsoft COCO dataset.", "Appendix, Benchmark of 2D Semantic Segmentation, Baselines"),
        anchor("The model is pre-trained on the ImageNet dataset.", "Appendix, Benchmark of 2D Semantic Segmentation, Baselines"),
        anchor("we adopt a faithful Pytorch reimplementation", "Appendix, Benchmark of 3D Semantic Segmentation, Baselines"),
        anchor(r"FCN \cite{Long2015CVPR} | 95.6 | 84.5 | 84.1 | 43.4 | 38.6 | 31.1 | 0.0 | 38.0 | 90.6 | 85.7 | 91.2 | 40.5 | 29.3 | 94.6 | 42.4 | 28.4 | 0.0 | 54.0", "2D Semantic Segmentation per-class table, FCN row", "table"),
        anchor(r"PSPNet \cite{Zhao2017CVPR} | 96.6 | 87.3 | 87.0 | 65.0 | 55.6 | 40.1 | 0.0 | 43.0 | 92.6 | 88.4 | 91.9 | 55.5 | 48.3 | 95.6 | 60.4 | 52.1 | 44.1 | 64.9", "2D Semantic Segmentation per-class table, PSPNet row", "table"),
        anchor("we establish these standard 2D benchmarks to investigate whether there is a performance gap between methods operating in 2D and 3D.", "Semantic Scene Understanding introduction"),
    ],
    "math_or_logic_trace": "Step 1 (class denominators): the 2D evaluation provides 19 classes and omits Train and Bus, leaving 17 classes in the per-class table. Step 2: the 3D evaluation omits Train and Bus and additionally discards Sky and ignores Rider, leaving 19-4=15 classes, and adds a static-regions-only restriction absent from the 2D description. Step 3 (recomputation, script output): the printed 2D per-class values average to FCN 54.0000 and PSPNet 64.9118 over 17 classes, matching the reported 54.0 and 64.9; on the shared 15-class subset (dropping Sky and Rider) they average to FCN 53.1667 and PSPNet 64.2200, drops of 0.8333 and 0.6918 points. Step 4 (baseline confounding): the 2D models described are ResNet-101 FCN/PSPNet with COCO-subset/ImageNet pretraining, whereas the 3D models are PointNet/PointNet++ PyTorch reimplementations with no comparable pretraining stated, and the inputs differ (images versus point locations and colours). Therefore an aggregate 3D-below-2D gap in the two tables cannot identify intrinsic task difficulty: class-set, test-population, input, and baseline effects are all entangled with the 2D/3D contrast. A like-for-like claim would need the same class list and population and comparable baselines, or a per-class comparison on the shared classes.",
    "verification_script": script_a,
    "verification_stdout": stdout_a,
    "related_flag_ids": [],
}

ticket_b = {
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Fused 3D generated-label confidence ignores frame disagreement and assigns certainty to unseen points",
    "summary": "For 3D labels, uncertainty is described as coming from the entropy of each point's label probabilities, and those confidences weight the 3D segmentation score. The fusion rule, however, first takes a majority label over frames and then averages confidence only over frames that already agree with that majority, deleting the dissenting frames from the certainty calculation. In a 51-to-49 split where each frame is 0.99 confident in its own label, the rule reports 0.99 for the majority label although averaging probabilities over all frames can give that label at most 0.5098. The same rule assigns confidence 1.0 to a point seen in no frame at all if a single class labels it uniquely. Contested and unseen points therefore enter the weighted 3D score as if certain, unlike the per-pixel entropy confidence used for images, so the weighted 3D scores are not calibrated in the way described.",
    "headline": "Some 3D points can be labelled almost certain even when frames almost evenly disagree, or when no frame saw the point.",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
        anchor("we obtain an uncertainty estimate for each pixel/3D point by computing the entropy over the respective marginal distribution.", "Label Transfer Method, inference description"),
        anchor("we take the majority of its inferred classes as its final label. The confidence of this 3D point is also averaged over confidence values of these points of the majority label.", "Appendix, Accumulation of Inferred 3D Label"),
        anchor("If a 3D point is not visible in any of the frames but is uniquely labeled by a single class, we assign this unique label to the 3D point and a confidence value of $1.0$.", "Appendix, Accumulation of Inferred 3D Label"),
        anchor(r"For 3D semantic segmentation, we also evaluate confidence weighted mIoU using \eqref{eq:weighted_iou}.", "Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric"),
        anchor(r"IoU = \frac{ \sum_{i\in{\{TP\}}}c_{i} }{ \sum_{i\in{\{TP, FP, FN\}}}c_{i}}", "Appendix, Benchmark of 2D Semantic Segmentation, Evaluation Metrics, weighted IoU definition"),
        anchor("using the inferred semantic/instance segmentation maps as pseudo ground-truth", "Semantic Scene Understanding introduction"),
    ],
    "math_or_logic_trace": "Step 1: the paper defines benchmark confidence from the entropy of the label marginal distribution and uses it as the weight c_i in IoU = sum over true positives of c_i divided by sum over the union of c_i. Step 2: for accumulated 3D points the stated fusion rule keeps the majority label but averages confidence only over majority-label observations, so dissenting frames contribute to the vote count but not to the reported certainty. Step 3 (script): take 51 frames labelling a point A"
                 " with marginal probability 0.99 for A and 49 frames labelling it B with probability 0.99 for B. Majority-only averaging reports 0.9900 for A. Averaging the A-marginal over all 100 frames can be at most (51*0.99 + 49*0.01)/100 = 0.5098, because in the B frames the A probability is at most 1-0.99=0.01; the rule therefore overstates the fused A certainty by at least 0.4802 in this example. Step 4: the same rule assigns confidence 1.0000 to a point with zero observing frames. Hence contested points can receive near-maximum weight and unseen points maximum weight in the confidence-weighted 3D IoU, contradicting the entropy-of-marginals description and making the 3D weights non-comparable to the per-pixel image confidences. The script encodes exactly these stated rules and the arithmetic above; it contains no workspace file reads.",
    "verification_script": script_b,
    "verification_stdout": stdout_b,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket_a, ticket_b],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the 2D per-class table averages: FCN values sum to 918.0 over 17 classes (54.0) and PSPNet values sum to 1103.5 over 17 classes (64.9118, reported 64.9), matching the headline 2D mIoU_class values; this arithmetic is clean.",
        "Counted the evaluation class sets from the metric descriptions (2D: 19 minus Train and Bus = 17; 3D: additionally minus Sky and Rider = 15, static regions only) and recomputed the 2D means on the shared 15 classes with a standalone script (FCN 53.1667, PSPNet 64.2200).",
        "Compared FCN and PSPNet class by class in the 2D per-class table: PSPNet is higher in 16 classes, ties Traffic Light at 0.0, and is lower in none, so the statement that PSPNet outperforms FCN in most classes is accurate.",
        "Compared the described baselines: 2D uses ResNet-101 FCN pretrained on a COCO subset and ResNet-101 PSPNet pretrained on ImageNet, while 3D uses PointNet/PointNet++ PyTorch reimplementations with no comparable pretraining stated; recorded this as part of the non-comparability ticket.",
        "Read the confidence-weighted IoU definition and the 3D label-accumulation rule, and ran a standalone majority-only-averaging illustration (51 vs 49 frames at 0.99 confidence) showing reported 0.9900 versus at most 0.5098 for the all-frame averaged marginal, plus confidence 1.0 for a point seen in zero frames.",
        "Checked whether category-level mIoU (FCN 77.6, PSPNet 82.2) can be recomputed from per-class IoUs alone: it cannot, because merged-category unions require pixel counts and within-category confusion counts that are not given, so no arithmetic ticket was opened on that basis.",
        "Read the semantic scene completion metric definitions (completeness, accuracy in observed regions, harmonic-mean F1, and label-conditioned weighted mIoU) and found them internally consistent as stated; no separate ticket was opened for that benchmark.",
        "Reviewed the deterministic forensic flags (none reported) and treated them as background only; both tickets rest on directly quoted metric definitions and recomputed table values.",
    ],
}
out = root/"analysis/pkt_281f3b3a8a85_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n")
print(out)
print("tickets", len(submission["new_tickets"]))
