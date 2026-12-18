import json, pathlib, subprocess, sys

root = pathlib.Path("/tmp/apr-swarm-work/paper_bacca5086396/data/papers/arxiv_2109_01903_4889b69cbb")
lines = (root/"parsed/paper.md").read_text().splitlines()
def line(n): # 1-based
    return lines[n-1].strip()

# Verify expected lines (1-based as in read output)
assert "demonstrate that WiSE-FT achieves better accuracy" in line(559), line(559)
assert line(952).startswith("| {} | ImageNet (IN)"), line(952)
assert line(954).startswith("| CoOp"), line(954)
assert "linear classifiere" in line(955), line(955)
assert "end-to-end" in line(956), line(956)

verification_script = '''# Standalone check of the CoOp comparison in the Appendix.
# Numbers are hardcoded exactly as printed in the CoOp comparison table
# (16 examples per class, ViT-B/16). Columns, in order:
# ImageNet, ImageNet-V2, ImageNet-R, ImageNet-A, ImageNet Sketch.
coop = [71.73, 64.56, 75.28, 49.93, 47.89]
wise_linear = [73.02, 65.19, 77.63, 49.81, 49.09]
wise_e2e = [72.38, 65.29, 78.47, 51.07, 49.72]
labels = ["ImageNet", "ImageNet-V2", "ImageNet-R", "ImageNet-A", "ImageNet Sketch"]

for name, vals in [("WiSE-FT linear classifier", wise_linear), ("WiSE-FT end-to-end", wise_e2e)]:
    diffs = [round(v - c, 2) for v, c in zip(vals, coop)]
    wins = sum(1 for d in diffs if d > 0)
    print(name + " minus CoOp by column:")
    for lab, d in zip(labels, diffs):
        print(f"  {lab}: {d:+.2f}")
    print(f"  columns ahead of CoOp: {wins} of 5")
print(f"Linear-classifier WiSE-FT minus CoOp on ImageNet-A: {wise_linear[3] - coop[3]:+.2f}")
print(f"End-to-end WiSE-FT minus CoOp on ImageNet-A: {wise_e2e[3] - coop[3]:+.2f}")
'''

out = subprocess.run([sys.executable, "-c", verification_script], capture_output=True, text=True, check=True)
stdout = out.stdout
print(stdout)

ticket = {
    "violation_type": "other",
    "severity": "low",
    "title": "CoOp comparison statement needs a variant qualification for ImageNet-A",
    "headline": "One WiSE-FT version slightly trails CoOp on ImageNet-A.",
    "impact_tier": "minor",
    "claim_ids": [],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": line(559),
            "location": "Appendix, Comparison with alternative methods, CoOp paragraph",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": line(952),
            "location": "Appendix CoOp comparison table, header row",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": line(954),
            "location": "Appendix CoOp comparison table, CoOp row",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": line(955),
            "location": "Appendix CoOp comparison table, linear-classifier WiSE-FT row",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": line(956),
            "location": "Appendix CoOp comparison table, end-to-end WiSE-FT row",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        }
    ],
    "summary": "The Appendix text says WiSE-FT beats CoOp on ImageNet and four derived shifts, and the accompanying comparison table lists two WiSE-FT versions trained on 16 examples per class. The end-to-end version does beat CoOp on all five columns. The linear-classifier version beats CoOp on ImageNet, ImageNet-V2, ImageNet-R and ImageNet Sketch, but on ImageNet-A it scores 49.81 against CoOp's 49.93, a shortfall of 0.12 points. The blanket sentence therefore needs to name the end-to-end version (or note the one small exception). This is a localized wording problem in a secondary comparison: the end-to-end result and the paper's main conclusions are unaffected, and the underlying numbers are printed in the table itself.",
    "math_or_logic_trace": "Subtracting CoOp from each WiSE-FT row in the Appendix CoOp table: linear-classifier differences are ImageNet +1.29, ImageNet-V2 +0.63, ImageNet-R +2.35, ImageNet-A -0.12, ImageNet Sketch +1.20 (ahead on 4 of 5 columns); end-to-end differences are +0.65, +0.73, +3.19, +1.14, +1.83 (ahead on 5 of 5). Because the table is printed to two decimal places, rounding cannot change the sign of the ImageNet-A gap: the linear-classifier value lies in [49.805, 49.815) and CoOp's in [49.925, 49.935), so the gap stays between about -0.13 and -0.11. Hence the unqualified statement holds for the end-to-end row but fails for the linear-classifier row on ImageNet-A.",
    "verification_script": verification_script,
    "verification_stdout": stdout,
    "related_flag_ids": []
}

submission = {
    "new_tickets": [ticket],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed all six additional-shift gains in the main-text list from the six-shift table (WILDS-FMoW worst-region +3.5, WILDS-iWildCam macro F1 +6.2, CIFAR-10.1 +1.7, CIFAR-10.2 +2.1, ImageNet-Vid-Robust pm-0 +9.0, YTBB-Robust pm-0 +23.2); every value matches the printed fine-tuned and half-and-half rows exactly, and the table labels make clear that the metrics differ across rows (top-1 accuracy, pm-0, worst-region accuracy and macro F1) and that the first two rows use a linear classifier while the rest use end-to-end fine-tuning.",
        "Checked the 'at most 0.3 points' reference-loss statement: the six-shift table gives WILDS-FMoW in-distribution accuracy 73.3 to 73.0 (-0.3) and WILDS-iWildCam in-distribution macro F1 52.1 to 55.8 (+3.7), and the corresponding figure annotations for the other four shifts show reference changes of -0.1 (ImageNet-Vid-Robust), -0.1 (YTBB-Robust) and gains for CIFAR-10.1 and CIFAR-10.2, so no reference loss exceeds 0.3 points.",
        "Recomputed the seven reference-dataset gains: the half-and-half model is above standard fine-tuning on all seven datasets (ImageNet +0.6, CIFAR-10 +0.7, CIFAR-100 +1.1, Cars +1.7, SUN397 +2.5 from the rounded values, with the table's printed gains for Describable Textures and Food-101 taken from unrounded values as confirmed by the appendix accuracy-versus-mixing figure, which annotates +2.8 and +1.6 points).",
        "Recomputed relative error reductions from the rounded accuracies (ImageNet about 4%, CIFAR-100 about 14%, Cars about 20%, Describable Textures about 15%, SUN397 about 13%, Food-101 about 29-30%, CIFAR-10 about 50% from rounded values) and checked rounding intervals: because accuracies are printed to one decimal place, the CIFAR-10 interval (roughly 44% to 55%) includes the stated 49% ceiling and the ImageNet interval includes 4%, and the authors demonstrably compute gains from unrounded values, so no arithmetic ticket was opened for the 4-to-49% summary or for the two 0.1-point parenthetical differences.",
        "Checked the 16-examples-per-class CoOp comparison column by column for both WiSE-FT versions (ticket 1): the end-to-end version is ahead of CoOp on all five columns, while the linear-classifier version is ahead on four and trails by 0.12 points on ImageNet-A.",
        "Triaged the deterministic forensics report (statcheck, GRIM, table-math and other checks, zero flags) and confirmed there were no flags to confirm or dismiss in this scope; also confirmed there are no replication files in the workspace, so the audit was limited to internal numerical consistency of the printed tables, text and figure annotations."
    ]
}

outpath = root/"analysis/pkt_f197a932e769_submission.json"
outpath.write_text(json.dumps(submission, indent=2))
print("wrote", outpath)
