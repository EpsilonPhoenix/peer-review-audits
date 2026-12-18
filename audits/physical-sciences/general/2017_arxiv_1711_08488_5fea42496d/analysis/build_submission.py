import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_7d15f0296953/data/papers/arxiv_1711_08488_5fea42496d")
py = "/home/epsilon/Desktop/auto-peer-review/.venv/bin/python"
def script_and_stdout(fname):
    p = root / "analysis" / fname
    out = subprocess.run([py, str(p)], capture_output=True, text=True, check=True).stdout
    return p.read_text(), out.rstrip("\n")

s1, o1 = script_and_stdout("verify_uncertainty.py")
s2, o2 = script_and_stdout("verify_confound.py")
s3, o3 = script_and_stdout("verify_factorial.py")
s4, o4 = script_and_stdout("verify_corner.py")

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
 {
  "violation_type": "non_significant_spin",
  "severity": "high",
  "title": "Small ablation gains presented as firm improvements without repeat runs or any measure of variability",
  "headline": "Several advertised improvements are only 0.4 to 2.8 points, and the paper gives no idea how much scores vary between runs",
  "impact_tier": "major",
  "claim_ids": ["C4", "C5"],
  "direction": "weakens",
  "summary": "The validation ablation tables report a single accuracy for each variant, with no repeat training runs, no spread or interval, and no count of validation cars for those tables. Yet close calls are treated as settled wins: adding the alignment step (T-Net) is said to contribute significantly for a 71.5 to 74.3 gain, normalizing the cls-reg loss gains only 71.8 to 72.2 (0.4 points), and the corner loss gains 72.2 to 74.3 (2.1 points). A simple scale check (script) shows the 0.4-point gain is far inside ordinary sampling noise and the 2.1-point gain also falls short at an illustrative validation size, while the 2.8-point T-Net gain is only borderline before any run-to-run training variation (random point sampling, augmentation and a single early-stopped snapshot) is even considered. The proper paired counts needed for a matched comparison are not reported either. Large gaps, such as regression-only 62.9 versus cls-reg 71.8, are not challenged here; what is not established is the ordering and attribution of the close variants that the text calls significant, critical or best.",
  "anchors": [
    anchor("extra alignment of object point cloud to object center by T-Net also contributes significantly to the performance", "Architecture Design Analysis, Effects of point cloud normalization paragraph"),
    anchor(r"| $\surd$ | $\surd$ | - | 71.5 |", "Normalization ablation table, frustum rotation + mask centralize row", "table"),
    anchor(r"| $\surd$ | $\surd$ | $\surd$ | 74.3 |", "Normalization ablation table, all three steps row", "table"),
    anchor("| cls-reg | - | 71.8 |", "Loss-formulation ablation table, plain cls-reg row", "table"),
    anchor("| cls-reg (normalized) | - | 72.2 |", "Loss-formulation ablation table, normalized cls-reg row", "table"),
    anchor("| cls-reg (normalized) | corner loss | 74.3 |", "Loss-formulation ablation table, normalized cls-reg plus corner loss row", "table"),
    anchor("We picked the early stopped (200 epochs) snapshot models for evaluation.", "Supplement, KITTI Training paragraph")
  ],
  "math_or_logic_trace": "Gaps recomputed from the printed accuracies: 74.3-71.5=2.8 pp (T-Net on top), 72.2-71.8=0.4 pp (normalization of cls-reg), 74.3-72.2=2.1 pp (corner loss on top). For two proportions near 0.72 the unpaired standard error of a difference at N=1929 is about 1.4-1.5 pp, giving z=0.28 for the 0.4 pp gap and z=1.47 for the 2.1 pp gap; the 2.8 pp gap gives z=1.96, i.e. borderline on sampling noise alone, with training-run variation entirely unreported (single early-stopped snapshot, no repeats). No paired discordant counts are given, so a matched test cannot be reconstructed from the tables.",
  "verification_script": s1,
  "verification_stdout": o1,
  "related_flag_ids": []
 },
 {
  "violation_type": "identification_flaw",
  "severity": "high",
  "title": "2D-versus-3D mask comparison mixes mask type with backbone, input representation and mask-model training data",
  "headline": "The 2D mask came from a model trained on a different dataset, so this comparison does not isolate the mask itself",
  "impact_tier": "major",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "summary": "In the comparison table for ways to get a 3D box, the PointNet with a 3D mask scores 74.3 against 61.6 for PointNet with a 2D mask, and the text attributes the gap to 2D masks being unable to cleanly segment the object in 3D. But the rows differ in more than mask type. The image-based baselines are VGG models on RGB-D image patches, while the proposed rows use PointNet on point clouds; and crucially the 2D mask is produced by an FCN trained from the COCO dataset, whereas the 3D mask PointNet is trained on KITTI with labels taken as all points inside the ground-truth 3D box. Training data, supervision source, architecture and input form therefore all change together with mask type. The size of these non-mask factors is comparable to the mask gap itself: with no mask at all, PointNet (33.5) already beats ConvNet (18.3) by 15.2 points, larger than the 12.7-point 3D-versus-2D mask gap. The table does show these particular implementations scoring in that order, and the authors fairly note the CNN baselines share the same box parameterization and losses; it does not isolate a clean causal advantage of 3D over 2D masking.",
  "anchors": [
    anchor("uses a FCN trained from the COCO dataset for 2D mask estimation", "Architecture Design Analysis, Comparing with alternative approaches paragraph, description of the second CNN baseline"),
    anchor(r"The baseline methods trained VGG \cite{simonyan2014very} models on ground truth boxes of RGB-D images and adopt the same box parameter and loss functions as our main method.", "Architecture Design Analysis, Comparing with alternative approaches paragraph, CNN baseline setup"),
    anchor("To get ground truth for 3D instance segmentation we simply consider all points that fall into the ground truth 3D bounding box as object points.", "Supplement, KITTI Training paragraph, 3D segmentation labels"),
    anchor("| ConvNet | - | image | 18.3 |", "Comparison table for 2D and 3D approaches, ConvNet no-mask row", "table"),
    anchor("| PointNet | - | point cloud | 33.5 |", "Comparison table for 2D and 3D approaches, PointNet no-mask row", "table"),
    anchor("| PointNet | 2D | point cloud | 61.6 |", "Comparison table for 2D and 3D approaches, PointNet 2D-mask row", "table"),
    anchor("| PointNet | 3D | point cloud | 74.3 |", "Comparison table for 2D and 3D approaches, PointNet 3D-mask row", "table"),
    anchor("since a 2D mask is not able to cleanly segment the 3D object, the performance is more than 12% worse than that with the 3D segmentation", "Architecture Design Analysis, Comparing with alternative approaches paragraph")
  ],
  "math_or_logic_trace": "Printed accuracies: PointNet 3D mask 74.3 minus PointNet 2D mask 61.6 = 12.7 pp (the attributed mask effect). With mask label held at 'none', PointNet 33.5 minus ConvNet 18.3 = 15.2 pp, which is purely an architecture-plus-representation change and is larger than 12.7 pp. The 2D mask source is an FCN trained from COCO while the 3D mask is trained with KITTI ground-truth-box labels, so mask dimensionality is not the only thing varying across the decisive rows.",
  "verification_script": s2,
  "verification_stdout": o2,
  "related_flag_ids": []
 },
 {
  "violation_type": "identification_flaw",
  "severity": "medium",
  "title": "Normalization and corner-loss ablations test key ingredients only inside the full combination",
  "headline": "Some ingredients were only tried on top of everything else, never on their own, so their individual credit is unclear",
  "impact_tier": "major",
  "claim_ids": ["C4", "C5"],
  "direction": "weakens",
  "summary": "The normalization table tests only 5 of the 8 possible combinations of frustum rotation, mask centering and the T-Net alignment step. The T-Net appears only with both other steps already on, so its 2.8-point gain is a purely conditional, on-top-of-everything-else effect, yet the text says the table shows how each normalization step helps. The two parameter-free steps also interact strongly: rotation alone gains 35.6 points over no normalization, but only 6.9 points once centering is already applied (interaction -28.7 points), so separate credit for each step cannot be read off. The loss table has the same structure: the corner loss appears in exactly one of four rows, only together with normalized cls-reg, with no corner-loss-plus-regression-only or corner-loss-plus-unnormalized row. The tables do support 'full pipeline beats no normalization / regression-only', but not independent contributions of every ingredient or a general benefit of the corner loss.",
  "anchors": [
    anchor(r"Tab. \ref{tab:pc_normalization} shows how each normalization step helps for 3D detection", "Architecture Design Analysis, Effects of point cloud normalization paragraph"),
    anchor("| - | - | - | 12.5 |", "Normalization ablation table, no-steps row", "table"),
    anchor(r"| $\surd$ | - | - | 48.1 |", "Normalization ablation table, rotation-only row", "table"),
    anchor(r"| - | $\surd$ | - | 64.6 |", "Normalization ablation table, centering-only row", "table"),
    anchor(r"| $\surd$ | $\surd$ | - | 71.5 |", "Normalization ablation table, rotation + centering row", "table"),
    anchor(r"| $\surd$ | $\surd$ | $\surd$ | 74.3 |", "Normalization ablation table, all three steps row", "table"),
    anchor("| regression only | - | 62.9 |", "Loss-formulation ablation table, regression-only row", "table"),
    anchor("| cls-reg (normalized) | corner loss | 74.3 |", "Loss-formulation ablation table, only corner-loss row", "table")
  ],
  "math_or_logic_trace": "All 2^3=8 combinations enumerated; tested set is {(0,0,0),(1,0,0),(0,1,0),(1,1,0),(1,1,1)}, missing {(0,0,1),(0,1,1),(1,0,1)} i.e. every T-Net combination except the full one. Conditional gains: rotation 48.1-12.5=35.6 alone vs 71.5-64.6=6.9 after centering; centering 64.6-12.5=52.1 alone vs 71.5-48.1=23.4 after rotation; interaction 71.5-48.1-64.6+12.5=-28.7 pp. In the loss table, corner loss occurs in 1 of 4 rows, always paired with normalized cls-reg.",
  "verification_script": s3,
  "verification_stdout": o3,
  "related_flag_ids": []
 },
 {
  "violation_type": "math_derivation_error",
  "severity": "low",
  "title": "Corner-loss weight is never given as a number and the printed corner-loss equation binds the wrong index",
  "headline": "How strongly the corner-loss term counts is never stated as a number, and its printed formula mixes up the index letters",
  "impact_tier": "minor",
  "claim_ids": ["C5"],
  "direction": "weakens",
  "summary": "The combined training loss includes the corner loss multiplied by a weight written only as the symbol gamma, and the ablation text credits the combination with the best result without ever stating the numeric weight used for the headline 74.3 score. A commented-out sweep in the paper source (weights 0.1, 1, 10, 50 scoring 72.4, 73.2, 74.3, 73.9) shows the choice moves the score by up to 1.9 points, comparable to the entire claimed corner-loss gain of 2.1 points, so the exact configuration behind the headline number cannot be reproduced from the rendered text. In addition, as printed, the second inner sum of the corner-loss equation runs over index i (already used for the size class) while its terms are written with corner index k, which is bound only in the first inner sum; the intended meaning is obvious from context, so this is a localized notation error rather than a results-changing one.",
  "anchors": [
    anchor(r"& L_{h-reg} + L_{s-cls} + L_{s-reg} + \gamma L_{corner})", "Training with Multi-task Losses, combined loss equation"),
    anchor(r"L_{corner} = \sum_{i=1}^{NS} \sum_{j=1}^{NH} \delta_{ij} min \{ \sum_{k=1}^{8} \| P_{k}^{ij} - P_{k}^{*}\|, \sum_{i=1}^{8} \| P_{k}^{ij} - P_{k}^{**} \| \}", "Training with Multi-task Losses, corner-loss equation as printed"),
    anchor("a combination of ``cls-reg'' loss (the classification and residual regression approach for heading and size regression) and a regularizing corner loss achieves the best result", "Architecture Design Analysis, Effects of regression loss formulation and corner loss paragraph"),
    anchor("| cls-reg (normalized) | corner loss | 74.3 |", "Loss-formulation ablation table, corner-loss row", "table"),
    anchor("| % | 10 | 74.3 |", "Commented-out corner-loss weight sweep in the paper source, gamma=10 row", "table")
  ],
  "math_or_logic_trace": "Commented sweep values hard-coded in the script: max-min = 74.3-72.4 = 1.9 pp across gamma in {0.1,1,10,50}, versus the claimed corner gain 74.3-72.2=2.1 pp. Equation inspection: outer sums bind i=1..NS and j=1..NH; first inner sum binds k=1..8; second inner sum is printed as sum_{i=1}^{8} over terms P_k^{ij}, so its bound index (i) does not match the corner index (k) used in the summand, and it rebinds the size-class index i.",
  "verification_script": s4,
  "verification_stdout": o4,
  "related_flag_ids": []
 }
]

submission = {
 "new_tickets": tickets,
 "checks_performed": [
  "Recomputed every gap quoted for claims C3-C5 and the v1/v2 architecture table from the printed accuracies (mask table, normalization table, loss table, PointNet architecture table) and confirmed the repeated full-model baseline of 74.3 is consistent across those tables; no single-column totals exist to re-add",
  "Checked the normalization ablation as a 2x2x2 factorial: enumerated all 8 combinations against the 5 tested rows, computed conditional gains in both orders and the -28.7 point interaction",
  "Checked the loss ablation for corner-loss coverage: counted corner-loss rows (1 of 4, only with normalized cls-reg) and recomputed the 8.9, 0.4 and 2.1 point steps",
  "Traced every row difference in the mask-comparison table back to the factors stated in the text (VGG on RGB-D patches, COCO-trained FCN 2D mask, KITTI ground-truth-box labels for the 3D mask, shared box parameterization/losses) and quantified the no-mask architecture gap (15.2 points)",
  "Ran a binomial scale check for the small gains (0.4, 2.1, 2.8 points) and confirmed the paper reports no repeat runs, spread, interval, paired counts or ablation validation count; large gaps were explicitly re-checked and left unchallenged",
  "Inspected the corner-loss definition and combined-loss equation for the numeric weight actually used and for index binding in the printed equation, and compared the commented gamma sweep range (1.9 points) with the claimed corner gain (2.1 points)",
  "Reviewed the deterministic forensics summary (9 checks, 0 flags) and the extracted claims against the target tables and sections; no arithmetic contradictions between text and tables were found beyond the design and reporting issues ticketed"
 ]
}
out = root / "analysis" / "pkt_3d549d34a00e_submission.json"
out.write_text(json.dumps(submission, indent=2))
print(out)
