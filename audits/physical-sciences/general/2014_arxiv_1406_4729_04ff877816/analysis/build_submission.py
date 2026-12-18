import json, subprocess, pathlib

script1 = '''import math
# Hardcoded numbers from the paper (no files are read):
# - Baseline networks: the pooling layer after the last convolutional layer
#   generates 6x6 feature maps, followed by two 4096-d fully-connected layers.
# - SPP comparison: pyramid {6x6, 3x3, 2x2, 1x1} = 50 bins.
# - Architecture table: last convolutional layer has 256 filters for
#   ZF-5/Convnet*-5 and 512 filters for Overfeat-5/Overfeat-7.
baseline_bins = 6 * 6
spp_bins = 6 * 6 + 3 * 3 + 2 * 2 + 1 * 1
fc_out = 4096
for name, filters in [("ZF-5 / Convnet*-5", 256), ("Overfeat-5 / Overfeat-7", 512)]:
    baseline = baseline_bins * filters * fc_out
    spp = spp_bins * filters * fc_out
    print(f"{name}: baseline fc6 weights={baseline}, SPP fc6 weights={spp}, extra={spp - baseline}, increase={(spp / baseline - 1) * 100:.1f}%")
print(f"bins: baseline={baseline_bins}, SPP={spp_bins}")
'''

script2 = '''import math
# Hardcoded from the paper (no files are read):
# - Sliding-window SPP level: win = ceil(a/n), str = floor(a/n), where a is
#   the feature-map side and n x n is the desired number of bins.
# - Output positions along one side = floor((a - win) / str) + 1.
# - The paper states a=13 (224 input example), a=18 for Overfeat at 224, and
#   a=10 for the 180x180 multi-size network.
def pooled_size(a, n):
    win = math.ceil(a / n)
    stride = math.floor(a / n)
    return win, stride, (a - win) // stride + 1

for a in (13, 18, 10):
    parts = []
    total = 0
    for n in (6, 3, 2, 1):
        win, stride, out = pooled_size(a, n)
        parts.append(f"n={n}: win={win} str={stride} out={out}")
        total += out * out
    print(f"a={a}: " + "; ".join(parts) + f"; total bins={total}")
'''

script3 = '''# Hardcoded from the paper's ImageNet validation table (no files are read).
# The table heading is "top-1 error (%)" only. Each cell below records the
# printed top-1 value and top5=None because no top-5 value is printed in
# that table for these rows.
table2 = {
    "(b) SPP single-size trained": {
        "ZF-5": (34.98, None),
        "Convnet*-5": (34.38, None),
        "Overfeat-5": (32.87, None),
        "Overfeat-7": (30.36, None),
    },
    "(c) SPP multi-size trained": {
        "ZF-5": (34.60, None),
        "Convnet*-5": (33.94, None),
        "Overfeat-5": (32.26, None),
        "Overfeat-7": (29.68, None),
    },
}
for row, cells in table2.items():
    top1 = sum(1 for top1_value, top5_value in cells.values() if top1_value is not None)
    top5 = sum(1 for top1_value, top5_value in cells.values() if top5_value is not None)
    print(f"{row}: top-1 reported for {top1} architectures; top-5 reported for {top5} architectures")
print("Text claim checked: top-1/top-5 errors of all architectures further drop")
'''

def run(s):
    r = subprocess.run(["python3", "-c", s], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()

out1, out2, out3 = run(script1), run(script2), run(script3)
print("---script1---\n" + out1)
print("---script2---\n" + out2)
print("---script3---\n" + out3)

submission = {
    "new_tickets": [
        {
            "violation_type": "identification_flaw",
            "severity": "high",
            "title": "Pooling comparison also adds 38.9% more weights to the next layer, with no capacity-matched check beyond ZF-5",
            "summary": "The reported error-rate drops are arithmetically correct, but the pooling comparison changes two things at once. The ordinary network feeds 36 pooled groups per final filter into the first 4096-wide fully-connected layer, whereas the 50-bin pyramid feeds 50 groups, adding about 14.7 million weights for ZF-5/Convnet*-5 and 29.4 million for Overfeat-5/Overfeat-7 (38.9% more in that layer). The paper's smaller 30-bin check, which uses fewer weights than the ordinary ZF-5 network and still improves top-1 error, is reported only for ZF-5. No equivalent capacity-matched check is shown for the other three architectures, so the statement that the gains for all four are solely due to multi-level pooling goes beyond the evidence presented. This does not dispute the measured error rates themselves; it weakens the causal attribution.",
            "headline": "The pooling comparison also adds far more learnable weights, and only one of the four networks gets a check showing the extra weights are not the cause",
            "impact_tier": "major",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "the pooling layer after the last convolutional layer generates $6\\times6$ feature maps, with two 4096-d fc layers",
                    "location": "Baseline Network Architectures",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "The pyramid is \\{6$\\times$6, 3$\\times$3, 2$\\times$2, 1$\\times$1\\} (totally 50 bins)",
                    "location": "Multi-level Pooling Improves Accuracy",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "Overfeat-5/7 | $96\\times7^2$, str 2 | $256\\times5^2$ | $512\\times3^2$",
                    "location": "Network architectures table",
                    "source_kind": "table",
                },
                {
                    "exact_quote": "these gains are solely because of multi-level pooling.",
                    "location": "Multi-level Pooling Improves Accuracy",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "we train another ZF-5 network with a different 4-level pyramid: \\{4$\\times$4, 3$\\times$3, 2$\\times$2, 1$\\times$1\\} (totally 30 bins). This network has fewer parameters than its no-SPP counterpart, because its fc$_6$ layer has 30$\\times$256-d inputs instead of 36$\\times$256-d.",
                    "location": "Multi-level Pooling Improves Accuracy",
                    "source_kind": "text",
                },
            ],
            "math_or_logic_trace": "Baseline input to the first fully-connected layer after pooling: 6x6=36 bins per last-conv filter. SPP input: 36+9+4+1=50 bins, i.e. 50/36-1=38.9% more weights into the same 4096 outputs. ZF-5/Convnet*-5 (256 last-conv filters): 36*256*4096=37,748,736 versus 50*256*4096=52,428,800 (+14,680,064). Overfeat-5/7 (512 filters): 36*512*4096=75,497,472 versus 50*512*4096=104,857,600 (+29,360,128). The only sub-baseline-parameter control described is the 30-bin ZF-5 network (30*256*4096=31,457,280 weights, fewer than the 36-bin baseline); no matched-parameter result is reported for Convnet*-5, Overfeat-5 or Overfeat-7. Hence capacity is ruled out as the explanation by direct evidence only for ZF-5, while the text attributes the gains for all four architectures solely to multi-level pooling.",
            "verification_script": script1,
            "verification_stdout": out1,
            "related_flag_ids": [],
        },
        {
            "violation_type": "math_derivation_error",
            "severity": "medium",
            "title": "Stated pooling window/stride recipe yields 9x9 bins, not 6x6, for the stated 180-pixel network",
            "summary": "The paper describes each pyramid level as sliding-window pooling with window size ceil(a/n) and stride floor(a/n), and says the same recipe is used for the 180-pixel network, whose final feature map is stated to be 10 by 10. For the finest 6 by 6 level that recipe gives window 2 and stride 1, which yields 9 positions along each side, not 6. The total would then be 95 bins per filter (81+9+4+1) instead of 50, contradicting the adjacent statement that the 180 and 224 networks have the same output length and exactly the same parameters in each layer. The recipe does give the intended counts for the 13 by 13 and 18 by 18 feature maps at 224 pixels, so this looks like a localized description error (some unstated cropping or adaptive pooling must have been used) rather than evidence that the reported error rates are wrong.",
            "headline": "The pooling recipe as written gives nine rows instead of six for the smaller training size, contradicting the claim that both sizes produce the same-length output",
            "impact_tier": "minor",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "where the window size $win=\\lceil a/n \\rceil$ and stride $str=\\lfloor a/n \\rfloor$",
                    "location": "Single-size training",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "The feature map size after conv$_5$ is $a$$\\times$$a=10\\times$10 in this case.",
                    "location": "Multi-size training",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "Then we still use $win=\\lceil a/n \\rceil$ and $str=\\lfloor a/n \\rfloor$ to implement each pyramid pooling level.",
                    "location": "Multi-size training",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "The output of the spatial pyramid pooling layer of this 180-network has the same fixed length as the 224-network.",
                    "location": "Multi-size training",
                    "source_kind": "text",
                },
            ],
            "math_or_logic_trace": "For a sliding-window level with window win, stride str and input side a, the number of output positions along one side is floor((a-win)/str)+1. With a=10 and n=6: win=ceil(10/6)=2, str=floor(10/6)=1, so output=floor((10-2)/1)+1=9, not the intended 6. Other levels at a=10 give 3, 2 and 1 as intended, so the total per filter would be 81+9+4+1=95 bins rather than 36+9+4+1=50, which cannot share the same next-layer weights with the 224 network. By contrast a=13 gives 6,3,2,1 and a=18 gives 6,3,2,1, confirming the failure is specific to the stated 180-pixel case.",
            "verification_script": script2,
            "verification_stdout": out2,
            "related_flag_ids": [],
        },
        {
            "violation_type": "other",
            "severity": "low",
            "title": "Multi-size text claims top-5 drops for all architectures, but the accompanying table reports top-1 only",
            "summary": "In the multi-size training discussion the paper states that the top-1 and top-5 errors of all architectures further drop. The accompanying ImageNet validation table, however, has a single top-1 error heading and reports only top-1 values for the single-size and multi-size rows of all four architectures. A multi-size top-5 value is given elsewhere only for Overfeat-7 (10.95% in the single-network comparison table), so the all-architecture top-5 part of the sentence cannot be checked from the numbers presented. The top-1 part is supported and arithmetically correct; this is a minor reporting gap, not a contradiction of the top-1 results.",
            "headline": "The text says top-5 error fell for every network under multi-size training, but the table behind the claim shows only top-1 error",
            "impact_tier": "minor",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "The top-1/top-5 errors of all architectures further drop.",
                    "location": "Multi-size Training Improves Accuracy",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "Error rates in the validation set of ImageNet 2012. All the results are obtained using standard 10-view testing.",
                    "location": "ImageNet validation error table caption",
                    "source_kind": "table",
                },
                {
                    "exact_quote": "|  |  | top-1 error (%) |",
                    "location": "ImageNet validation error table heading",
                    "source_kind": "table",
                },
            ],
            "math_or_logic_trace": "The validation table's only error heading is 'top-1 error (%)'. Hardcoding its eight SPP cells (single-size: 34.98, 34.38, 32.87, 30.36; multi-size: 34.60, 33.94, 32.26, 29.68) gives top-1 reported for 4 of 4 architectures in each row and top-5 reported for 0 of 4 in each row. The sentence extending the drop claim to top-5 for all architectures therefore has no supporting values in the table it accompanies; the single multi-size top-5 figure elsewhere in the paper is Overfeat-7 only (10.95%).",
            "verification_script": script3,
            "verification_stdout": out3,
            "related_flag_ids": [],
        },
    ],
    "checks_performed": [
        "Recomputed every bracketed gain in the ImageNet validation table (single-size and multi-size versus the no-pooling baselines for ZF-5, Convnet*-5, Overfeat-5 and Overfeat-7) and the single-size-to-multi-size increments (0.38, 0.44, 0.61 and 0.68 points); all matched the printed values within rounding.",
        "Recomputed the single-view full-image versus centre-crop top-1 differences (0.46, 0.50, 0.46 and 1.32 points favouring the full image for ZF-5 single-size, ZF-5 multi-size, Overfeat-7 single-size and Overfeat-7 multi-size); all matched and the claimed direction held in every row.",
        "Recomputed pyramid bin totals (36+9+4+1=50 and 16+9+4+1=30), first fully-connected-layer weight counts for 36-bin versus 50-bin inputs at 256 and 512 last-convolution filters, and sliding-window pooling output sizes for feature-map sides 13, 18 and 10 under the stated window/stride recipe.",
        "Recomputed the multi-view test count (five scales with 18 views plus six distinct views at the smallest scale = 96 views, plus two full-image views) and the top-5 changes 10.95% to 9.36% (1.59 points) to 9.14% (a further 0.22 points), matching the single-network comparison table (27.86% top-1 validation, 9.14% top-5 validation, 9.08% top-5 test) and confirming the ILSVRC 2014 leaderboard order in the competition table.",
        "Checked the reported 30-bin ZF-5 control (35.06/14.04 versus 34.98/14.14 for 50 bins and 35.99/14.76 for no pooling) and confirmed its first-layer input is smaller than the baseline as stated (30x256 versus 36x256); cross-checked all headline numbers in the target sections against the printed tables and the deterministic forensics output (no flags reported).",
    ],
}

path = pathlib.Path("analysis/pkt_368af652a0df_submission.json")
path.write_text(json.dumps(submission, indent=2) + "\n")
print("wrote", path)
