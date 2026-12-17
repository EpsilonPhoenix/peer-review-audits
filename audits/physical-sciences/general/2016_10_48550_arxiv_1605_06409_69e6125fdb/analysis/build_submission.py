import json
import subprocess
import sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_a5db44bfc663/data/papers/10_48550_arxiv_1605_06409_69e6125fdb")
paper_lines = (root / "parsed/paper.md").read_text(encoding="utf-8").splitlines()

def line(n):
    # n is 1-based, matching the read tool output
    return paper_lines[n - 1]

# sanity checks that the extracted lines are the intended ones
expected = {
    160: "k2(C + 1)-channel",
    198: "average pooling",
    215: "no learnable layer after",
    343: "21-class fc layer",
    345: "Class-specific RPN",
    347: "conv5 layers",
    349: "global pooling",
    495: "further demonstrated",
    496: "unable to converge",
    497: "able to converge",
    498: "61.7%",
}
for n, needle in expected.items():
    assert needle in line(n), (n, line(n))

def anchor(n, location):
    return {
        "exact_quote": line(n),
        "location": location,
        "source_kind": "text",
        "file_path": "parsed/paper.md",
    }

OUR = "Our approach"
COMP = "Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies"

verification_script = '''# Hardcoded numbers from Table 2 in the paper (VOC 2007 test mAP, percent)
# and the channel formula k^2 * (C + 1) with C = 20 object categories plus background.
rfcn_7x7 = 76.6
faster_rcnn = 76.4
naive_7x7 = 68.9
naive_1x1 = 61.7
class_specific_rpn = 67.6
cats_plus_background = 20 + 1

print(f"R-FCN 7x7 minus naive 7x7 = {round(rfcn_7x7 - naive_7x7, 1)} points")
print(f"R-FCN 7x7 minus class-specific RPN = {round(rfcn_7x7 - class_specific_rpn, 1)} points")
print(f"R-FCN 7x7 minus standard Faster R-CNN = {round(rfcn_7x7 - faster_rcnn, 1)} points")
print(f"Both single-bin variants: naive 1x1 converged at {naive_1x1}%, R-FCN k=1 reported as fail")
for k in (1, 3, 7):
    print(f"k={k}: scoring channels = {k*k*cats_plus_background}, box channels = {4*k*k}")
print(f"Scoring-channel ratio k=7/k=1 = {(49*cats_plus_background)//cats_plus_background}")
'''

run = subprocess.run([sys.executable, "-c", verification_script], capture_output=True, text=True)
assert run.returncode == 0, run.stderr
verification_stdout = run.stdout
if verification_stdout.endswith("\n"):
    verification_stdout = verification_stdout[:-1]

ticket = {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Table 2 comparisons do not isolate position-sensitive score maps from head, pooling and capacity changes",
    "summary": (
        "In Table 2 of the paper, R-FCN with 7 by 7 bins scores 76.6% on VOC 2007, compared with 68.9% for the "
        "naive Faster R-CNN, 67.6% for the class-specific RPN and 76.4% for standard Faster R-CNN, and the text "
        "says the failure of the single-bin R-FCN further demonstrates the importance of position-sensitivity. "
        "Those rivals are not single-change versions of R-FCN: the naive model pools features after conv5 and then "
        "applies a learned 21-class layer to each region, whereas R-FCN has no learned layer after its pooling and "
        "pools score maps by averaging; the class-specific RPN is a differently trained dense detector whose "
        "classifier is replaced and which is placed on conv5. The single-bin R-FCN also shrinks the final scoring "
        "layer from 1,029 channels (49 bins times 21 classes) to 21 channels, and the paper itself reports that the "
        "similarly single-bin naive model does converge, reaching 61.7%, because it pools rich features into a "
        "learned layer. The reported scores can stand, but Table 2 does not isolate position-sensitive score maps "
        "as the cause of the gain."
    ),
    "headline": "The tests meant to prove the new spatial feature are not comparing like with like, so they cannot show that feature alone caused the improvement.",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor(160, OUR),
        anchor(198, OUR),
        anchor(215, OUR),
        anchor(343, COMP),
        anchor(345, COMP),
        anchor(347, COMP),
        anchor(349, COMP),
        anchor(495, COMP),
        anchor(496, COMP),
        anchor(497, COMP),
        anchor(498, COMP),
    ],
    "math_or_logic_trace": (
        "1) Channel count: VOC has C=20 classes plus background (21). The paper's formula k^2(C+1) gives 21 scoring "
        "channels at k=1 and 49*21=1029 at k=7 (49 times as many); the sibling box head 4k^2 gives 4 vs 196 channels. "
        "So the k=1 test changes head size/capacity together with the number of spatial bins. "
        "2) Internal contrast: both R-FCN at k=1 and naive Faster R-CNN at 1x1 have a single bin and no explicit "
        "within-region spatial bins, yet the reported outcomes differ (fail vs a converged 61.7%), and they differ in "
        "documented architecture: the naive model applies a learned 21-class layer per region after pooling conv5 "
        "features, while R-FCN has no learnable layer after pooling and uses average pooling of per-class score maps "
        "(global pooling within the region at k=1). Bin count alone therefore cannot explain both outcomes; the "
        "head/pooling differences co-vary with the result. "
        "3) Other Table 2 rivals likewise differ in more than position-sensitive maps: the naive model has a "
        "post-pooling learned layer, and the class-specific RPN is a dense detector trained with its classifier "
        "replaced and placed on conv5 with the a trous trick. Hence the gaps 76.6-68.9=7.7 points and "
        "76.6-67.6=9.0 points establish that the whole R-FCN design performs well, not that position-sensitive "
        "score maps alone explain the gain. No arithmetic error in the reported mAP values is alleged."
    ),
    "verification_script": verification_script,
    "verification_stdout": verification_stdout,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket],
    "checks_performed": [
        "Recomputed the stride ablation in Our approach: 76.6 - 74.0 = 2.6 points for conv5 with the a trous trick at stride 16 versus conv5 at stride 32, matching the text; the conv4 stride-16 value (72.5) was checked as a depth change, not a stride-only change, and the paper states the RPN stays on conv4 so proposals are unaffected by the a trous change, so no ticket was opened on the a trous arithmetic or design.",
        "Recomputed all Table 2 gaps on VOC 2007: R-FCN 7x7 76.6 minus naive Faster R-CNN 7x7 68.9 = 7.7 points, minus class-specific RPN 67.6 = 9.0 points, minus standard Faster R-CNN 76.4 = 0.2 points (correctly described as on par), and standard Faster R-CNN 76.4 minus class-specific RPN 67.6 = 8.8 points (correctly described as about 9 points); no table arithmetic error was found.",
        "Checked the stated matching conditions for Table 2 (all competitors use the a trous trick and no hard-example mining, same VOC 07+12 training data and VOC 2007 test evaluation) and confirmed the R-FCN 76.6 value without hard-example mining matches the without-OHEM row in Table 3.",
        "Checked the single-bin contrast inside the paper: R-FCN at k=1 is reported as unable to converge while naive Faster R-CNN at 1x1 converges at 61.7%, and verified from the channel formula k^2(C+1) with C=20 that the scoring head drops from 1029 channels at k=7 to 21 at k=1 (box head 196 to 4), which grounds the one ticket opened.",
        "Triaged the deterministic forensics summary (9 checks run, 0 flags) in the assigned scope and found no flagged statistic to confirm or dismiss; also noted that the paper reports no repeated runs or uncertainty for these single-run mAP values, but opened no ticket on that generic point because the large Table 2 gaps and the correctly hedged 0.2-point on-par gap do not depend on it.",
    ],
}

out = root / "analysis/pkt_ae482ca66cc0_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
print("--- verification_stdout ---")
print(verification_stdout)
