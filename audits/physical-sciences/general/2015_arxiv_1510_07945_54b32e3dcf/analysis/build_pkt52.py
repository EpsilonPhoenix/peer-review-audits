import json, subprocess, sys, textwrap

script_c1 = '''import math

# Legend values hardcoded from the OTB50/OTB100 precision and success
# figures in "Evaluation on OTB". Precision is at 20 pixels; success is AUC.
# tcrit is the two-sided 5% critical value for a paired t-test:
# df=49 for 50 sequences and df=99 for 100 sequences.
rows = [
    ("OTB50 precision at 20 pixels (runner-up MUSTer)", 50, 0.948, 0.865, 2.010),
    ("OTB50 success AUC (runner-up MUSTer)", 50, 0.708, 0.641, 2.010),
    ("OTB100 precision at 20 pixels (runner-up CNN-SVM)", 100, 0.909, 0.814, 1.984),
    ("OTB100 success AUC (runner-up MUSTer)", 100, 0.678, 0.575, 1.984),
]
for label, n, mdnet, runner_up, tcrit in rows:
    gap = mdnet - runner_up
    # A paired t-statistic would be gap / (sd_of_paired_differences / sqrt(n)).
    # Solving gap / (sd / sqrt(n)) = tcrit gives the largest sd that reaches p<0.05.
    max_sd_for_p_lt_05 = gap * math.sqrt(n) / tcrit
    print(f"{label}: n={n}, MDNet={mdnet:.3f}, runner-up={runner_up:.3f}, gap={gap:.3f}, largest paired-difference SD that would reach two-sided p<0.05 is {max_sd_for_p_lt_05:.3f}")
print("The paper reports no per-sequence paired differences, spread, interval or test for OTB, so a p-value cannot be calculated from these aggregate gaps alone.")
'''

script_c3 = '''# Legend values hardcoded from the OTB100 internal-comparison precision
# and success figures in "Evaluation on OTB".
precision_at_20px = {"MDNet": 0.909, "MDNet-BB": 0.891, "SDNet": 0.865, "MDNet-BB-HM": 0.816}
success_auc = {"MDNet": 0.678, "MDNet-BB": 0.650, "SDNet": 0.645, "MDNet-BB-HM": 0.602}

# Two-factor layout for bounding-box regression (BB) and hard negative mining (HM).
cells = {
    (True, True): "MDNet (reported)",
    (False, True): "MDNet-BB (reported)",
    (False, False): "MDNet-BB-HM (reported)",
    (True, False): "MDNet without hard negative mining but with bounding-box regression (NOT reported)",
}
for (bb, hm), label in cells.items():
    print(f"BB={'on' if bb else 'off'}, HM={'on' if hm else 'off'}: {label}")

for name, values in [("precision at 20 pixels", precision_at_20px), ("success AUC", success_auc)]:
    bb_effect_with_hm = values["MDNet"] - values["MDNet-BB"]
    hm_effect_without_bb = values["MDNet-BB"] - values["MDNet-BB-HM"]
    multi_domain_effect = values["MDNet"] - values["SDNet"]
    print(f"{name}: bounding-box effect with HM on = {bb_effect_with_hm:.3f}; HM effect with BB off = {hm_effect_without_bb:.3f}; full MDNet minus SDNet = {multi_domain_effect:.3f}")
print("HM effect with BB on cannot be calculated because the BB-on/HM-off version is missing, so any BB-by-HM interaction is also unidentified.")
'''

script_c4 = '''# Attribute names hardcoded from the caption of the eight-attribute
# success-plot figure in "Evaluation on OTB" (caption spelling retained).
shown_attributes = [
    "fast motion",
    "background clutter",
    "illumination variation",
    "in-plain rotation",
    "low resolution",
    "occlusion",
    "out of view",
    "scale variation",
]
print(f"Number of attributes shown: {len(shown_attributes)}")
print(f"Motion blur in the shown list: {'motion blur' in shown_attributes}")

# AUC values hardcoded from the eight per-attribute success-plot legends:
# (attribute, number of sequences, MDNet AUC, best other tracker AUC).
rows = [
    ("fast motion", 39, 0.675, 0.546),
    ("background clutter", 31, 0.676, 0.581),
    ("illumination variation", 38, 0.689, 0.599),
    ("in-plane rotation", 51, 0.655, 0.551),
    ("low resolution", 9, 0.621, 0.454),
    ("occlusion", 49, 0.646, 0.552),
    ("out of view", 14, 0.627, 0.494),
    ("scale variation", 64, 0.658, 0.510),
]
margins = []
for name, n, mdnet, best_other in rows:
    margin = mdnet - best_other
    margins.append(margin)
    print(f"{name} (n={n}): MDNet={mdnet:.3f}, best other={best_other:.3f}, margin={margin:.3f}")
print(f"MDNet is ahead in all {len(rows)} shown attributes; smallest margin={min(margins):.3f}, largest margin={max(margins):.3f}.")
print("No motion-blur plot or AUC is among the eight shown, so the figure does not itself support handling of motion blur.")
'''

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout

tickets = [
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Hard-negative-mining benefit in the full tracker is not isolated",
        "headline": "One key test version is missing, so the benefit of hard-example mining in the full tracker is unproven.",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "The internal OTB100 comparisons show the full tracker ahead of the three listed variants, and the legend gaps are positive: removing bounding-box adjustment lowers precision at 20 pixels by 0.018 and success AUC by 0.028, while also removing hard-example mining lowers them further by 0.075 and 0.048. However, hard-example mining is only removed in a version that already lacks bounding-box adjustment. The version with bounding-box adjustment but without hard-example mining is never reported, so the paper does not measure the mining step's effect inside the full tracker and cannot rule out an interaction between the two steps. The broad conclusion that each component helps therefore goes beyond the tested combinations, even though the full tracker's overall lead is not in question.",
        "anchors": [
            {
                "exact_quote": "We also investigate two additional versions of our tracking algorithm---MDNet without bounding box regression (MDNet--BB) and MDNet without bounding box regression and hard negative mining (MDNet--BB--HM).",
                "location": "Evaluation on OTB, internal comparisons paragraph",
                "source_kind": "text"
            },
            {
                "exact_quote": "The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.",
                "location": "Evaluation on OTB, internal comparisons paragraph",
                "source_kind": "text"
            },
            {
                "exact_quote": "The effectiveness of our multi-domain pretraining technique is tested by comparison with the single-domain learning method (SDNet), where the network is trained with a single branch using the data from multiple sequences.",
                "location": "Evaluation on OTB, internal comparisons paragraph",
                "source_kind": "text"
            }
        ],
        "math_or_logic_trace": "Let Y(B,H) be an OTB100 score with bounding-box regression B and hard-negative mining H. Reported cells are Y(1,1)=full MDNet (0.909 precision, 0.678 success), Y(0,1)=MDNet-BB (0.891, 0.650), and Y(0,0)=MDNet-BB-HM (0.816, 0.602). The identifiable contrasts are the bounding-box effect with mining on, Y(1,1)-Y(0,1)=0.018 precision and 0.028 success, and the mining effect with bounding-box regression off, Y(0,1)-Y(0,0)=0.075 and 0.048. The mining effect in the full configuration, Y(1,1)-Y(1,0), requires the unreported Y(1,0) cell (bounding-box regression on, mining off). Without that cell neither that effect nor the interaction [Y(1,1)-Y(1,0)]-[Y(0,1)-Y(0,0)] is identified; claiming each component helps in the full algorithm implicitly assumes the interaction is zero. The separate full-minus-SDNet gaps (0.044 precision, 0.033 success) concern multi-domain pretraining and do not fill the missing cell.",
        "verification_script": script_c3,
        "verification_stdout": run(script_c3),
        "related_flag_ids": []
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Motion blur is mentioned as reported but is not among the eight attributes shown",
        "headline": "The text mentions motion blur results, but the eight attribute charts do not include motion blur.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": "The attribute figure does support the narrower ranking claim: in the paper's own per-attribute success legends MDNet has the highest AUC in all eight shown attributes, with margins over the best other tracker ranging from 0.090 to 0.167. The problem is breadth. The text says results are also reported for attributes such as motion blur, and then describes the figure as showing the tracker handles all kinds of challenging situations, yet the figure caption lists exactly eight attributes and motion blur is not one of them; no motion-blur plot or AUC is presented. So the all-situations wording extends beyond the evidence actually shown, without affecting MDNet's first-place AUC in the eight displayed subsets.",
        "anchors": [
            {
                "exact_quote": "For detailed performance analysis, we also report the results on various challenge attributes in OTB100, such as occlusion, rotation, motion blur, etc.",
                "location": "Evaluation on OTB, attribute analysis paragraph",
                "source_kind": "text"
            },
            {
                "exact_quote": "The success plots for eight challenge attributes: fast motion, background clutter, illumination variation, in-plain rotation, low resolution, occlusion, out of view, and scale variation.",
                "location": "Evaluation on OTB, caption of the eight-attribute success-plot figure",
                "source_kind": "text"
            },
            {
                "exact_quote": "Figure \\ref{fig:otb_attributes} demonstrates that our tracker effectively handles all kinds of challenging situations that often require high-level semantic understanding.",
                "location": "Evaluation on OTB, attribute analysis paragraph",
                "source_kind": "text"
            }
        ],
        "math_or_logic_trace": "Counting the caption list gives 8 attributes: fast motion, background clutter, illumination variation, in-plane rotation (spelled in-plain in the caption), low resolution, occlusion, out of view, and scale variation. Motion blur is absent from that set, so the set of attributes with shown evidence does not contain an attribute the text names as reported. For the eight shown subsets the hardcoded legend AUCs give MDNet margins over the best other tracker of 0.090 (illumination variation) to 0.167 (low resolution, only 9 sequences), confirming first place where plots exist and localising the flaw to the unshown motion-blur/all-situations breadth rather than to the eight rankings.",
        "verification_script": script_c4,
        "verification_stdout": run(script_c4),
        "related_flag_ids": []
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "low",
        "title": "Outperformance is called significant with no statistical test or uncertainty reported for OTB",
        "headline": "The paper calls its lead significant without reporting a statistical test or an uncertainty range.",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "MDNet's aggregate leads in the OTB figures are clear: over the runner-up, precision at 20 pixels is higher by 0.083 on OTB50 and 0.095 on OTB100, and success AUC is higher by 0.067 and 0.103. But the text describes this as outperforming the other trackers significantly, while the OTB evaluation reports no per-sequence test, confidence interval, spread, or repeated-run variation, even though the tracker itself uses random candidate sampling and a randomly initialised final layer. Aggregate gaps alone cannot yield a p-value because the sequence-to-sequence spread of the paired differences is not given. This does not show the lead is unreal; it shows the statistical meaning of significantly is asserted rather than demonstrated.",
        "anchors": [
            {
                "exact_quote": "It clearly illustrates that our algorithm, denoted by MDNet, outperforms the state-of-the-art trackers significantly in both measures.",
                "location": "Evaluation on OTB, opening results paragraph",
                "source_kind": "text"
            },
            {
                "exact_quote": "Precision and success plots on OTB50 \\cite{otb1} and OTB100 \\cite{otb2}. The numbers in the legend indicate the representative precisions at 20 pixels for precision plots, and the area-under-curve scores for success plots.",
                "location": "Evaluation on OTB, caption of the OTB50/OTB100 precision and success figure",
                "source_kind": "text"
            }
        ],
        "math_or_logic_trace": "The unit for an OTB comparison is the sequence (n=50 for OTB50, n=100 for OTB100), not the frame, because frames within a sequence are highly dependent. A paired test needs the standard deviation s of the per-sequence score differences: t = gap/(s/sqrt(n)). The figures give only the mean gaps (0.083, 0.067, 0.095, 0.103). Solving for the largest s that would reach two-sided p<0.05 gives thresholds of 0.292, 0.236, 0.479 and 0.519 respectively, but s itself is nowhere reported, so p cannot be computed from the paper. The verification script reproduces the gaps and these thresholds from the hardcoded legend values.",
        "verification_script": script_c1,
        "verification_stdout": run(script_c1),
        "related_flag_ids": []
    }
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Extracted the legend values from the paper's OTB50 and OTB100 precision-at-20-pixels and success-AUC figures and recomputed MDNet's gaps over the runner-up for all four combinations (0.083, 0.067, 0.095 and 0.103); MDNet is first in all four.",
        "Checked the comparator count: the text lists six named trackers plus the benchmark's top two (eight comparators), matching the eight comparators plus MDNet shown in each figure legend.",
        "Verified internal consistency: MDNet's internal-comparison legend values on OTB100 (0.909 precision, 0.678 success AUC) exactly match its main OTB100 figure values.",
        "Recomputed the internal-comparison gaps (bounding-box effect 0.018/0.028, hard-mining effect without bounding-box regression 0.075/0.048, full-minus-SDNet 0.044/0.033) and enumerated the bounding-box by hard-mining combinations to identify the missing cell.",
        "Checked all eight per-attribute success legends: MDNet has the highest AUC in each, with margins of 0.090 to 0.167 over the best other tracker (attribute subset sizes range from 9 sequences for low resolution to 64 for scale variation), and compared the caption's attribute list against the motion blur mention in the text.",
        "Read the pretraining statement for the OTB evaluation (58 sequences from VOT2013/VOT2014/VOT2015 excluding OTB100 videos) and searched the paper for any OTB significance test, interval, spread measure or random seed; none is reported for OTB, and no internal contradiction of the exclusion count was found from numbers given in the paper.",
        "Triaged the deterministic forensics summary (nine checks, zero flags) and found no flagged item relevant to the OTB scope; all tickets above are based on independent recomputation from the figures and text."
    ]
}

out = "/tmp/apr-swarm-work/paper_413661668890/data/papers/arxiv_1510_07945_54b32e3dcf/analysis/pkt_52da8c032c01_submission.json"
with open(out, "w") as f:
    json.dump(submission, f, indent=2)
print("wrote", out)
for t in tickets:
    print("---", t["title"])
    print(t["verification_stdout"])
