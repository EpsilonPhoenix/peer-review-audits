import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_8407b78c2dea/data/papers/arxiv_1412_6550_9f20b15cc7")
def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text()
    out = subprocess.check_output(["python3", str(p)], text=True)
    return code, out

s1, o1 = script_and_stdout("check_fitnet3.py")
s2, o2 = script_and_stdout("check_13layer.py")
s3, o3 = script_and_stdout("check_budgets.py")

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "high",
            "title": "FitNet 3 computation in Table 1 does not match its listed architecture",
            "headline": "FitNet 3 is listed as using about 392 million multiplications, but its own listed layers add up to only about 324 million.",
            "impact_tier": "major",
            "claim_ids": ["C5"],
            "direction": "weakens",
            "summary": "Recomputing multiplications from the appendix FitNet architectures (32x32 input, zero-padded 3x3 convolutions, two filters per listed maxout unit, pooling 32 to 16 to 8 to 1) reproduces Table 1 for FitNet 1 (30.15M computed vs about 30M listed), FitNet 2 (107.78M vs about 108M) and FitNet 4 (381.75M vs about 382M), but gives only 323.95M for FitNet 3 versus about 392M listed, a 68.05M gap. The fully-connected and softmax layers add less than 0.14M multiplications, so they cannot explain the gap. The same counting, with a 1000-filter fully-connected layer that reproduces FitNet 1 at 249,576 parameters versus about 250K and FitNet 2 at 861,928 versus about 862K, predicts 1,503,304 parameters for FitNet 3 rather than about 1.6M. Table 1 also reverses the ordering: the architectures give FitNet 3 below FitNet 4, while Table 1 lists FitNet 3 above FitNet 4. This distorts the middle point of the speed and size trade-off, although the FitNet 1, 2 and 4 rows that support the main conclusion check out.",
            "anchors": [
                {"exact_quote": "| FitNet 3 | 13 | $\\sim$1.6M | $\\sim$392M | $91.10%$ | 1.37 | 5.62 |", "location": "Trade-off Between Model Performance and Efficiency, Table 1, FitNet 3 row", "source_kind": "table"},
                {"exact_quote": "| FitNet 4 | 19 | $\\sim$2.5M | $\\sim$382M | $\\mathbf{91.61%}$ | 1.52 | 3.60 |", "location": "Trade-off Between Model Performance and Efficiency, Table 1, FitNet 4 row", "source_kind": "table"},
                {"exact_quote": "kernel size $3 \\times 3$, followed by a maxout non-linearity with two linear", "location": "Appendix, FitNets description of convolution and maxout layers", "source_kind": "appendix"},
                {"exact_quote": "| FitNet 1 | FitNet 2 | FitNet 3 | FitNet 4 |", "location": "Appendix, performance-efficiency FitNet architecture table header", "source_kind": "table"}
            ],
            "math_or_logic_trace": "For each network, multiplications = sum over layers of (input units x 2 x output units x 9 x height x width), with input units = 3 for the image and the previous layer's units thereafter, and heights 32, 16, 8 in the three blocks. This gives convolution totals 30.08M, 107.64M, 323.81M and 381.62M for FitNets 1-4; adding fully-connected (last units x 1000) plus softmax (500 x 10) gives 30.15M, 107.78M, 323.95M and 381.75M. Table 1 lists about 30M, 108M, 392M and 382M, so only FitNet 3 disagrees (392 - 323.95 = 68.05M, about 21 percent above the computed total). Parameter totals with the same fully-connected counting are 249,576, 861,928, 1,503,304 and 2,544,712 versus about 250K, 862K, 1.6M and 2.5M listed.",
            "verification_script": s1,
            "verification_stdout": o1,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "high",
            "title": "Claimed 13-layer training exceeds the stated depth experiment",
            "headline": "The depth study as described stops at 11 layers, yet the text claims hint training trained a 13-layer network at the smallest budget.",
            "impact_tier": "major",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "summary": "The depth experiment is described as training networks with 3, 5, 7 and 9 convolutional layers followed by a fully-connected layer and a softmax layer, i.e. 5, 7, 9 and 11 layers in total, and its architecture table is headed 5, 7, 9 and 11 layers. The same section nevertheless states that hint-based training is able to train 13-layer networks of 30M multiplications. A 13-layer network in this counting would need 11 convolutional layers, which appears neither in the stated design nor in the architecture table; the 13-layer FitNet elsewhere in the paper uses hundreds of millions of multiplications, not 30M. The depth actually demonstrated at the 30M budget is therefore overstated by two layers, although training up to 11 layers still exceeds the stated limits for standard backpropagation (5 layers) and knowledge distillation (7 layers).",
            "anchors": [
                {"exact_quote": "For each computational budget, we train networks composed of 3, 5, 7 and 9", "location": "Assisting the training of deep networks, description of the depth experiment design", "source_kind": "text"},
                {"exact_quote": "convolutional layers, followed by a fully-connected layer and a softmax layer.", "location": "Assisting the training of deep networks, description of the depth experiment design", "source_kind": "text"},
                {"exact_quote": "HT tends to ease these optimization issues and is able to train 13-layer networks of 30M multiplications.", "location": "Assisting the training of deep networks, discussion of hint-based training limits", "source_kind": "text"},
                {"exact_quote": "| 5 Layer | 7 Layer | 9 Layer | 11 Layer |", "location": "Appendix, depth-experiment architecture table header", "source_kind": "table"}
            ],
            "math_or_logic_trace": "Stated design: convolutional layers [3, 5, 7, 9] plus 2 further layers (fully-connected and softmax) gives total layers [5, 7, 9, 11], maximum 11. The claim is 13 layers at the 30M budget, exceeding the design maximum by 13 - 11 = 2 layers. No 13-layer (11-convolution) architecture is listed for this experiment.",
            "verification_script": s2,
            "verification_stdout": o2,
            "related_flag_ids": []
        },
        {
            "violation_type": "identification_flaw",
            "severity": "medium",
            "title": "Depth comparison budgets are not actually equal across depths",
            "headline": "Networks compared as if they used the same computation actually differ by up to about 11 percent in multiplications.",
            "impact_tier": "minor",
            "claim_ids": ["C2", "C3"],
            "direction": "weakens",
            "summary": "The paper frames the depth study as comparing deeper and shallower networks at a fixed computational budget, described as approximately 30M and 107M multiplications. Recomputing the listed architectures gives, at the nominal 30M budget, 27.20M multiplications for the 5-layer network, 29.27M for 7 layers, 29.86M for 9 layers and 30.15M for 11 layers; at the nominal 107M budget the totals are 101.58M, 104.53M, 106.30M and 107.78M. The 11-layer network therefore uses 10.8 percent more multiplications than the 5-layer network at the smaller budget and 6.1 percent more at the larger budget. The reported fixed-budget gains of deeper over shallower hint-trained networks are thus partly confounded by extra computation given to the deeper models, so attributing the whole gain to depth alone overstates how tightly the budgets were matched. The budgets are described as approximate and the accuracy gains are large, so this is a minor distortion rather than a reversal of the depth finding.",
            "anchors": [
                {"exact_quote": "We compare networks of increasing depth given a fixed computational", "location": "Analysis of empirical results, introduction to the depth comparison", "source_kind": "text"},
                {"exact_quote": "consider two computational budgets of approximately 30M and 107M", "location": "Assisting the training of deep networks, budget description", "source_kind": "text"},
                {"exact_quote": "than shallower ones given a fixed computational budget. Indeed, considering", "location": "Assisting the training of deep networks, fixed-budget depth claim", "source_kind": "text"}
            ],
            "math_or_logic_trace": "Using the same multiplication counting that reproduces Table 1 for FitNets 1, 2 and 4, the depth-experiment architectures total 27.20M, 29.27M, 29.86M and 30.15M at the nominal 30M budget and 101.58M, 104.53M, 106.30M and 107.78M at the nominal 107M budget. Ratios for the deepest versus shallowest: 30.15/27.20 - 1 = 10.8 percent more at 30M nominal, and 107.78/101.58 - 1 = 6.1 percent more at 107M nominal.",
            "verification_script": s3,
            "verification_stdout": o3,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed Table 1 compression rates from the listed parameter counts (teacher about 9M divided by each FitNet count) and confirmed they match for all rows.",
        "Recomputed multiplications and parameters for FitNets 1-4 from the appendix layer-by-layer architectures (3x3 zero-padded convolutions, two filters per maxout unit, pooling 32 to 16 to 8 to 1); FitNets 1, 2 and 4 match Table 1, FitNet 3 does not.",
        "Checked Table 1 layer counts against the appendix architectures: 9, 9, 11 and 17 convolutional layers plus fully-connected and softmax give the listed 11, 11, 13 and 19 layers.",
        "Recomputed multiplications for every depth-experiment architecture in the appendix table at both the 30M and 107M budgets and compared the totals across depths 5, 7, 9 and 11 layers.",
        "Checked the stated depth-experiment design (3, 5, 7 and 9 convolutional layers) and architecture table headers against the claim of training 13-layer networks at 30M multiplications.",
        "Checked the accuracy differences quoted in the trade-off section against Table 1 accuracies; the 1.3 percent decrease for FitNet 1 and the up-to-1.6 percent gain for FitNet 4 match relative-percent calculations, and the 0.9 percent FitNet 2 gain matches the absolute 0.88-point difference, so no ticket was opened for these.",
        "Checked the quoted 7-layer gain at the 107M budget (89.45 percent to 90.1 percent is a 0.65-point increase, reported as 0.7 percent at one decimal place) and found it consistent within rounding.",
        "Reviewed the deterministic forensics summary (9 checks run, 0 flags) and confirmed no replication files were present to audit code against the tables."
    ]
}
out = root / "analysis" / "pkt_7d22b5346e8f_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n")
print(f"wrote {out}")
# verify anchors verbatim in paper.md
paper = (root / "parsed" / "paper.md").read_text()
for t in submission["new_tickets"]:
    for a in t["anchors"]:
        ok = a["exact_quote"] in paper
        print("ANCHOR", ok, a["exact_quote"][:80])
        if not ok:
            raise SystemExit(f"anchor not found: {a['exact_quote']!r}")
print("all anchors found verbatim")
