import json
import pathlib
import subprocess
import sys

root = pathlib.Path("/tmp/apr-swarm-work/paper_12d83e24b968/data/papers/arxiv_1711_07319_5dcb7e3344")
paper = (root / "parsed/paper.md").read_text()

script_ohem = (root / "analysis/check_ohem.py").read_text()
script_margins = (root / "analysis/check_margins.py").read_text()
out_ohem = subprocess.run([sys.executable, str(root / "analysis/check_ohem.py")], capture_output=True, text=True, check=True).stdout
out_margins = subprocess.run([sys.executable, str(root / "analysis/check_margins.py")], capture_output=True, text=True, check=True).stdout

def anchor(quote, location, kind):
    assert quote in paper, f"quote not found: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind}

ticket1 = {
    "violation_type": "other",
    "severity": "low",
    "title": "Claimed superiority over OHEM is not backed by any OHEM result in the mining comparisons",
    "summary": (
        "In the Online Hard Keypoints Mining section, the authors write that their method is more stable than OHEM "
        "(online hard example mining) and outperforms the OHEM strategy in accuracy. Tables 6 and 7, however, only compare "
        "their own keypoint-level mining (called L2 loss* in Table 7) against ordinary L2 loss and against different choices "
        "of the mined count M; no row reports a pose model trained with OHEM, and no stability measure is given. The supported "
        "comparison is the 0.8-point gain over ordinary L2 loss (69.4 versus 68.6), so this unsupported superiority claim is a "
        "localized problem rather than a refutation of the mining gain itself."
    ),
    "headline": "A rival method is declared beaten even though no result for it appears in the comparison tables",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        anchor(
            "As a result, our method is more stable, and outperforms OHEM strategy in accuracy.",
            "Online Hard Keypoints Mining section",
            "text",
        ),
        anchor(
            "``L2 loss*'' means L2 loss with online hard keypoints mining.",
            "Table 7 caption (loss-function comparison)",
            "table",
        ),
        anchor(
            "| L2 loss | L2 loss* | 69.4 |",
            "Table 7, row pairing L2 loss in GlobalNet with L2 loss* in RefineNet",
            "table",
        ),
    ],
    "math_or_logic_trace": (
        "Logic check, no file reads: (1) The quoted sentence asserts two comparisons against OHEM: greater stability and higher accuracy. "
        "(2) Table 7 defines its starred loss as the authors' own online hard keypoint mining, not OHEM, and its five rows are only the "
        "combinations of no loss / ordinary L2 loss / L2 loss* across the two stages, with scores 68.2, 68.6, 68.5, 69.4 and 69.1. "
        "(3) Table 6 varies only the mined count M (6, 8, 10, 12, 14, 17). (4) Counting every row label in Tables 3-7 hardcoded in the "
        "verification script gives 23 labels and 0 rows naming an OHEM pose-loss comparator, so no OHEM accuracy value exists from which "
        "a difference, or any stability ordering, could be computed. (5) The separate mining-versus-ordinary-L2 comparison is computable "
        "and correct: 69.4 - 68.6 = 0.8 AP, which is why the impact is minor rather than critical for claim C3."
    ),
    "verification_script": script_ohem,
    "verification_stdout": out_ohem,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "multiple_comparisons",
    "severity": "medium",
    "title": "Winning ablation settings rest on 0.1-0.4 point single-score margins with no repeat-run spread",
    "summary": (
        "The ablation choices rest on single reported scores with no repeat runs or spread measure. The mined count M=8 is called best "
        "although it leads the next choices by only 0.4 points (69.4 versus 69.0 in Table 6); the chosen RefineNet design leads the "
        "one-bottleneck design by only 0.2 points (69.4 versus 69.2 in Table 4); and adding the second feature level improves the score "
        "by only 0.1 points (68.4 versus 68.3 in Table 5). All of these choices were compared on the same COCO minival set, so picking "
        "the largest of several single scores can reward run-to-run noise. This does not overturn the larger arithmetic gains (2.0 points "
        "for RefineNet without mining and 0.8 points for mining), but the ranking of the winning settings is not established."
    ),
    "headline": "Top settings were chosen by gaps as small as 0.1 points, with no sign of how much scores vary between retrainings",
    "impact_tier": "major",
    "claim_ids": ["C2", "C3"],
    "direction": "weakens",
    "anchors": [
        anchor(
            "For $M = 8$, the performance of second stage achieves the best result for the balanced training between hard keypoints and simple keypoints.",
            "Online Hard Keypoints Mining section",
            "text",
        ),
        anchor(
            "| AP (OKS) | 68.8 | 69.4 | 69.0 | 69.0 | 69.0 | 68.6 |",
            "Table 6, mined-count sweep row (M = 6, 8, 10, 12, 14, 17)",
            "table",
        ),
        anchor(
            "| GlobalNet + 1 bottleneck +Concat | 69.2 | 6.92G |",
            "Table 4, one-bottleneck RefineNet design row",
            "table",
        ),
        anchor(
            "| ours (CPN) | 69.4 | 6.20G |",
            "Table 4, chosen RefineNet design row",
            "table",
        ),
        anchor(
            "| $C_2$ | 68.3 | 5.02G |",
            "Table 5, C2-only connection row",
            "table",
        ),
        anchor(
            r"| $C_2\sim C_3$ | 68.4 | 5.50G |",
            "Table 5, C2 to C3 connection row",
            "table",
        ),
        anchor(
            "Unless otherwise specified, all experiments are evaluated on MS COCO minival dataset in this subsection.",
            "Ablation Experiment opening paragraph",
            "text",
        ),
    ],
    "math_or_logic_trace": (
        "Arithmetic plus selection logic, no file reads: (1) Table 6 gives AP 69.4 at M=8 and 69.0 at M=10, 12 and 14, so the winning margin "
        "is 69.4 - 69.0 = 0.4 AP after searching 6 mined counts. (2) Table 4 gives 69.4 for the chosen design versus 69.2 for the "
        "one-bottleneck design, a margin of 0.2 AP across 3 RefineNet designs. (3) Table 5 gives 68.4 for C2~C3 versus 68.3 for C2 only, "
        "a margin of 0.1 AP across 4 connection choices. (4) The ablation opening states all experiments in the subsection use the same "
        "COCO minival set, and the paper reports one score per setting with no repeated runs and no spread, so none of these three winning "
        "margins can be separated from run-to-run variation, and selecting the maximum of several single scores is biased upward by noise. "
        "(5) For scale, the larger gains do check out arithmetically (68.6 - 66.6 = 2.0 AP for RefineNet without mining; 69.4 - 68.6 = 0.8 AP "
        "for mining), hence major for the best-setting sub-claims in C2/C3 but not critical to the headline direction of those claims."
    ),
    "verification_script": script_margins,
    "verification_stdout": out_margins,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the Table 3 gains: RefineNet without mining 68.6 - 66.6 = 2.0 AP and mining 69.4 - 68.6 = 0.8 AP; both match the text.",
        "Recomputed the Table 7 contrasts: removing GlobalNet supervision from the mining model 69.4 - 68.5 = 0.9 AP and adding mining to GlobalNet 69.4 - 69.1 = 0.3 AP; both match the text.",
        "Cross-checked repeated configurations across Tables 3-7 (GlobalNet only 66.6 AP at 3.90G FLOPs; CPN* 68.6 AP; full CPN 69.4 AP at 6.20G FLOPs) and found them consistent, including M=17 in Table 6 reproducing the no-mining 68.6 AP.",
        "Verified Table 4 (chosen design 69.4 ahead of 69.2 and 68.5; gain over GlobalNet only 2.8 AP) and Table 5 (scores rise monotonically 68.3, 68.4, 69.1, 69.4 as levels are added), and Table 3 speed-accuracy dominance (CPN 69.4 AP at 6.20G FLOPs versus 8-stage hourglass 66.9 AP at 19.48G FLOPs).",
        "Searched the full text for repeat runs, seeds, standard deviations or error bars for the ablations and found none; margins for the winning settings were recomputed in the standalone margin script (0.4, 0.2 and 0.1 AP).",
        "Checked every row label in Tables 3-7 for an OHEM pose-loss comparator (23 labels, 0 matching rows) with the standalone OHEM script; only ordinary L2 loss and the authors' L2 loss* are compared.",
        "Reviewed the deterministic forensics file (no flags) and confirmed each arithmetic statement in the Cascaded Pyramid Network and Online Hard Keypoints Mining sections independently rather than relying on those automated checks.",
    ],
}

out_path = root / "analysis/pkt_b571a7ab5e69_submission.json"
out_path.write_text(json.dumps(submission, indent=2) + "\n")
print(f"wrote {out_path}")
print("anchors verified against parsed/paper.md")
