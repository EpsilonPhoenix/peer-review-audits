import json, subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
analysis = Path(__file__).resolve().parent

def script_and_stdout(name):
    p = analysis / name
    text = p.read_text()
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True).stdout
    return text, out.rstrip("\n")

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

s1, o1 = script_and_stdout("check_c5_random.py")
s2, o2 = script_and_stdout("check_c4_selffer.py")
s3, o3 = script_and_stdout("check_c4_percent.py")

tickets = [
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Random-filter results at layer 3 and above record failure to converge, not random-feature quality",
        "summary": "Section 4.3 reports that random frozen layers fall to near-chance from layer 3 onward and concludes that even features transferred from a distant task beat random filters. Footnote 5 says the three-random-layer training loss failed to converge and reached only chance-level validation performance, and the text allows that different settings might converge much better. The Figure 3 random-panel markers also bounce at layers 4 to 7 (about 0.019, 0.050, 0.015 and 0.015, versus 0.001 at layer 3), which is not a stable measure of how good random features are. Layers 1 and 2 did produce usable scores (about 0.492 and 0.403 from a 0.576 starting point), so the narrower trained-beats-random comparison at those layers is supported, but the layer 3-and-above part mainly records training failure under the main training settings.",
        "headline": "Scores for three or more random layers came from training that never got going, so they do not show random features are poor.",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "anchors": [
            anchor("drops to near-chance levels for layers 3+, which suggests that getting random weights to work in", "Section 4.3 'Random Weights', discussion of Figure 3 top-right panel", "text"),
            anchor("5For example, the training loss of the network with three random layers failed to converge, producing only", "Section 4.3, footnote 5", "footnote"),
            anchor("chance-level validation performance. Much better convergence may be possible with different hyperparameters.", "Section 4.3, footnote 5", "footnote"),
            anchor("initialization details to enable much better performance for random weights.5", "Section 4.3 'Random Weights', caveats on the random-weight comparison", "text"),
            anchor("Second, transferring even from a distant task is better than using random filters. One possible reason", "Section 4.3 'Random Weights', discussion of Figure 3 bottom panel", "text"),
            anchor("Top right: Performance when the first n layers consist of random,", "Figure 3 caption, top-right panel description", "text"),
        ],
        "math_or_logic_trace": "Chance for 1,000 classes is 1/1000 = 0.001. Figure 3 top-right markers read approximately, for n=0..7: 0.576, 0.492, 0.403, 0.001, 0.019, 0.050, 0.015, 0.015. Drops versus n=0 are 0.084, 0.173, 0.575, 0.557, 0.526, 0.561, 0.561. Only n=3 sits at chance (1.0x chance); n=4 to 7 are 15x to 50x chance yet still low in absolute terms, and n=5 minus n=4 = +0.031 while n=6 minus n=5 = -0.035, a non-monotonic bounce across single runs. The n=3 score relative to its base is -0.575, which is 0.275 beyond the bottom panel axis limit of -0.30, so layers 3 and above are not even plotted on that normalized scale. Footnote 5 states that training with three random layers failed to converge and that much better convergence may be possible with different hyperparameters, so the n>=3 scores confound the quality of random features with failure to train the upper layers under the main schedule. At n=1 and n=2 the dissimilar-task drops are about -0.003 and 0.009 versus random drops of 0.084 and 0.173 (gaps of 0.087 and 0.164), so the low-layer trained-beats-random comparison survives.",
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Dissimilar-task comparison has no same-task control to separate task distance from lost co-adaptation",
        "summary": "For random splits, the paper separates a drop caused by breaking layers that had adapted to each other from a drop caused by features fitting the first task too closely, using a same-task copy as a control; at layers 3 to 5 the first cause dominates. The man-made/natural experiment in Section 4.2 reports only the two fully trained bases and the cross-task transfers, with no same-task copies for the man-made or natural bases. Figure 3's bottom panel subtracts only each base score, so the faster-growing dissimilar-task curve combines both causes. The final-layer gap (25.0 versus 8.3 points) is unlikely to be explained away entirely, because the similar-task same-task copy is back near base by layer 7, but the size of the task-distance effect at layers 3 to 6 cannot be separated from a possibly different layer-teamwork effect in the man-made/natural bases.",
        "headline": "The far-apart-task test lacks a same-task control, so part of its extra drop could come from breaking up layers that had learned to work together.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": [
            anchor("The upper-left subplot of Figure 3 shows the accuracy of a baseA and baseB network (white circles)", "Section 4.2 'Dissimilar Datasets', description of Figure 3 top-left panel", "text"),
            anchor("and BnA and AnB networks (orange hexagons). Lines join common target tasks. The upper of the", "Section 4.2 'Dissimilar Datasets', description of Figure 3 top-left panel", "text"),
            anchor("drop from lost co-adaptation and the drop from features that are less and less general. On layers", "Section 4.1, interpretation 4 (decomposition of the frozen-transfer drop)", "text"),
            anchor("3, 4, and 5, the first effect dominates, whereas on layers 6 and 7 the first effect diminishes and", "Section 4.1, interpretation 4 (decomposition of the frozen-transfer drop)", "text"),
            anchor("is nearly back to the base level, as is layer 7. As we get closer and closer to the final, 500-way", "Section 4.1, interpretation 2 (same-task copy performance by layer)", "text"),
            anchor("after subtracting the performance of their individual base cases. These normalized performances", "Section 4.3, description of Figure 3 bottom panel normalization", "text"),
            anchor("(red diamonds), all normalized by subtracting their base level performance.", "Figure 3 caption, bottom panel description", "text"),
        ],
        "math_or_logic_trace": "By the paper's own Section 4.1 decomposition, total frozen-transfer drop = lost-co-adaptation drop + representation-specificity drop. Figure 3 bottom-panel mean drops (base minus transfer) read approximately: dissimilar [0.000, -0.003, 0.009, 0.032, 0.073, 0.130, 0.166, 0.250] and similar [0.000, -0.003, 0.001, 0.006, 0.025, 0.047, 0.045, 0.083] for n=0..7. Their difference is [0.000, 0.000, 0.008, 0.026, 0.048, 0.083, 0.121, 0.167]. Per-direction final drops from the top-left panel are 0.254 (natural target) and 0.246 (man-made target), mean 0.250, matching the bottom panel. If the unreported man-made/natural same-task drops exceeded the random-split same-task drops by the differences above, the whole dissimilar/similar gap at that layer would be lost co-adaptation rather than task distance. The text says the co-adaptation effect dominates the similar-task drop at layers 3 to 5, exactly where the break-even differences are only 0.026, 0.048 and 0.083. At layer 7 the similar-task same-task copy is nearly back to base, so a specificity gap probably remains unless the man-made/natural bases behave very differently (break-even excess 0.167), which is unmeasured. Hence the curve shape and attribution are weakened (major), while the final-layer descriptive gap is not overturned (not critical).",
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Figure 3 final-layer drops of 8% versus 25% are percentage points, not relative percents",
        "summary": "Section 4.3 calls the final-layer drops 8% for similar tasks and 25% for dissimilar tasks. Figure 3's bottom axis is in accuracy units from 0.00 down to -0.30, so these are 8 and 25 percentage points. From the similar-task base accuracy of 0.625, an 8-point drop is a 12.8% relative drop; for the two dissimilar targets, whose base accuracies read from Figure 3 are about 0.653 and 0.537, drops of about 0.254 and 0.246 are 38.9% and 45.8% relative drops. The labelling understates the relative gap and does not change its direction, so it is a localized reporting error.",
        "headline": "The quoted 8% and 25% final drops are percentage points, not percent drops from the starting score.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": [
            anchor("with a drop by the final layer for similar tasks of only 8% vs. 25% for dissimilar tasks.", "Section 4.3 'Random Weights', discussion of Figure 3 bottom panel", "text"),
            anchor("Relative top-1 accuracy (higher is better)", "Figure 3, bottom panel axis label", "text"),
            anchor("−0.30", "Figure 3, bottom panel axis tick labels (0.00 to -0.30 in accuracy units)", "text"),
            anchor("attains a top-1 accuracy of 0.625, or 37.5% error. This error is lower than the 42.5% top-1 error", "Section 4.1, interpretation 1 (500-class base accuracy)", "text"),
        ],
        "math_or_logic_trace": "Percent relative drop = percentage-point drop / base accuracy x 100. Similar tasks: 0.08 / 0.625 x 100 = 12.8%, final accuracy 0.545. Natural target: 0.254 / 0.653 x 100 = 38.9%, final 0.399. Man-made target: 0.246 / 0.537 x 100 = 45.8%, final 0.291. Mean dissimilar base (0.653+0.537)/2 = 0.595 with mean drop 0.250 gives a 42.0% relative drop. Chance levels are 1/449 = 0.223% and 1/551 = 0.181%, a difference of only 0.041 percentage points, so chance adjustment does not change these conversions. The bottom axis runs 0.00 to -0.30 in accuracy units, confirming that 0.08 and 0.25 are percentage-point drops; calling them 8% and 25% understates the relative dissimilar/similar gap (42.0% versus 12.8%) without reversing it.",
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read Section 4.2 (dissimilar man-made/natural split), Section 4.3 (random weights), the Figure 3 caption and axis labels, the supplement's man-made/natural split section, and Section 4.1 interpretations 1, 2 and 4 for the decomposition logic and base accuracies needed to audit the dissimilar/random comparisons.",
        "Verified the dissimilar split arithmetic in the supplement: artifact 522 classes plus organism 410 classes plus 68 manually assigned classes equals 1000; counted the manual lists in the text (29 man-made and 39 natural, totalling 68) and checked 551-522=29 and 449-410=39.",
        "Recovered Figure 3 marker positions from the PDF vector drawing commands and calibrated them against the plotted axis tick positions; checked that the top-left per-direction final drops (about 0.254 natural target, 0.246 man-made target) average to 0.250 and match the bottom panel, and that the similar-task bottom-panel final drop is about 0.083, matching the text's 25% versus 8% when read as percentage points.",
        "Checked internal consistency between Figure 3 top-left and bottom panels at every layer: subtracting each direction's own base (about 0.653 for the 449-class natural target and 0.537 for the 551-class man-made target) reproduces the bottom-panel mean dissimilar curve within rounding, despite an 11.6-point base gap whose chance-level component is only 1/449-1/551 = 0.041 percentage points.",
        "Computed chance levels for 449, 500, 551 and 1000 classes (0.223%, 0.200%, 0.181% and 0.100%) and converted the quoted final drops to relative percents (similar 12.8%; natural 38.9%; man-made 45.8%) to test whether the normalization choice could overturn the dissimilar/similar ordering; it cannot, it strengthens it.",
        "Read the Figure 3 top-right random-filter markers (about 0.576, 0.492, 0.403, 0.001, 0.019, 0.050, 0.015, 0.015 for n=0..7), noted that the n=0 marker matches the 1000-class base accuracy of 0.575 (42.5% error), computed drops versus n=0 and multiples of the 0.001 chance level, and checked the non-monotonic layers 4-7 values and the -0.575 relative score at n=3 against the bottom panel axis limit of -0.30.",
        "Searched Section 4.2 and the Figure 3 caption for any same-task (selffer) control for the man-made/natural bases and found only the two base networks and cross-task transfers are reported; compared this with Section 4.1, where the same-task copy is what separates lost co-adaptation from specificity.",
        "Checked that Section 4.3 does not state the random-filter target dataset, initialization distribution or number of draws in the text, and that the bottom-panel conclusion in the text is stated without the n>=3 non-convergence qualification given in footnote 5.",
        "Reviewed forensics.json (no flags) and confirmed there are no replication files and no numeric table for Figure 3 in the extracted tables (only Table 1 and Table S1), so all Figure 3 checks were recomputations from the reported text values and the plotted markers, embedded as hardcoded numbers in the verification scripts.",
    ],
}

out = root / "analysis" / "pkt_aa39af942226_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"], "|", t["impact_tier"], "|", t["claim_ids"])
