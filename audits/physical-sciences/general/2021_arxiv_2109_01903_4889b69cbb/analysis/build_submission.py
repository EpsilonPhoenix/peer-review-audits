import json, re, subprocess, pathlib, sys
ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_bacca5086396/data/papers/arxiv_2109_01903_4889b69cbb")
OUT = ROOT / "analysis/pkt_2bc6efc78b0c_submission.json"

SCRIPT1 = r'''# Values transcribed from the paper's appendix sweep tables for
# CLIP ViT-L/14@336px and CLIP ViT-B/16 (the alpha=0.00 rows), plus the
# main-results Table 1 zero-shot (PyTorch) row.
# Columns: ImageNet, IN-V2, IN-R, IN-Sketch, ObjectNet, IN-A,
#          Avg shifts, Avg ref.+shifts
cols = ["ImageNet", "IN-V2", "IN-R", "IN-Sketch", "ObjectNet", "IN-A", "Avg shifts", "Avg ref.+shifts"]
vit_l_e2e_alpha0 = [76.6, 70.5, 89.0, 60.9, 68.5, 77.6, 73.3, 74.9]
vit_l_lc_alpha0 = [76.6, 70.5, 89.0, 60.9, 69.1, 77.7, 73.4, 75.0]
vit_b_e2e_alpha0 = [68.3, 61.9, 77.6, 48.2, 53.0, 49.8, 58.1, 63.2]
vit_b_lc_alpha0 = [68.4, 62.6, 77.6, 48.2, 53.8, 50.0, 58.4, 63.4]
for label, e2e, lc in [
    ("ViT-L/14@336px", vit_l_e2e_alpha0, vit_l_lc_alpha0),
    ("ViT-B/16", vit_b_e2e_alpha0, vit_b_lc_alpha0),
]:
    diffs = [round(l - e, 1) for l, e in zip(lc, e2e)]
    print(label, "linear-classifier alpha=0 minus end-to-end alpha=0:", dict(zip(cols, diffs)))
    print(label, "number of differing columns:", sum(1 for d in diffs if d != 0.0),
          "largest absolute difference:", max(abs(d) for d in diffs))
print("Main Table 1 zero-shot (PyTorch) row equals ViT-L linear-classifier alpha=0 row:",
      vit_l_lc_alpha0 == [76.6, 70.5, 89.0, 60.9, 69.1, 77.7, 73.4, 75.0])
'''

SCRIPT2 = r'''# Optimal-alpha rows from the main-results Table 1, and the full
# end-to-end sweep for CLIP ViT-L/14@336px from the appendix.
# Columns: ImageNet, IN-V2, IN-R, IN-Sketch, ObjectNet, IN-A,
#          Avg shifts, Avg ref.+shifts
cols = ["ImageNet", "IN-V2", "IN-R", "IN-Sketch", "ObjectNet", "IN-A", "Avg shifts", "Avg ref.+shifts"]
e2e_opt = [87.1, 79.5, 90.3, 65.0, 72.1, 81.0, 77.4, 81.9]
lc_opt = [85.3, 76.9, 89.8, 63.0, 70.7, 79.7, 75.9, 80.2]
for label, row in [("E2E optimal row", e2e_opt), ("LC optimal row", lc_opt)]:
    mean_shifts = sum(row[1:6]) / 5
    print(label, "mean of displayed five shifts:", round(mean_shifts, 2),
          "reported Avg shifts:", row[6], "difference:", round(mean_shifts - row[6], 2))
    print(label, "(ImageNet + reported Avg shifts)/2:", round((row[0] + row[6]) / 2, 2),
          "reported Avg ref.+shifts:", row[7])
# alphas 0.00, 0.05, ..., 1.00 for CLIP ViT-L/14@336px end-to-end:
sweep = [
    (0.00, [76.6, 70.5, 89.0, 60.9, 68.5, 77.6, 73.3, 74.9]),
    (0.05, [78.7, 72.6, 89.6, 62.2, 69.5, 79.0, 74.6, 76.7]),
    (0.10, [80.4, 74.2, 89.9, 63.1, 70.4, 79.8, 75.5, 78.0]),
    (0.15, [81.9, 75.4, 90.1, 63.8, 71.1, 80.4, 76.2, 79.1]),
    (0.20, [83.2, 76.5, 90.3, 64.3, 71.6, 80.8, 76.7, 80.0]),
    (0.25, [84.2, 77.5, 90.3, 64.6, 72.1, 81.0, 77.1, 80.7]),
    (0.30, [85.1, 78.3, 90.3, 64.9, 72.1, 81.0, 77.3, 81.2]),
    (0.35, [85.7, 78.7, 90.1, 65.0, 72.0, 81.0, 77.4, 81.6]),
    (0.40, [86.2, 79.2, 89.9, 65.0, 71.9, 80.7, 77.3, 81.8]),
    (0.45, [86.6, 79.4, 89.6, 64.9, 71.6, 80.6, 77.2, 81.9]),
    (0.50, [86.8, 79.5, 89.4, 64.7, 71.1, 79.9, 76.9, 81.8]),
    (0.55, [87.0, 79.3, 88.9, 64.5, 70.7, 79.1, 76.5, 81.8]),
    (0.60, [87.1, 79.2, 88.5, 64.1, 70.1, 78.2, 76.0, 81.5]),
    (0.65, [87.1, 79.3, 87.8, 63.6, 69.6, 77.4, 75.5, 81.3]),
    (0.70, [87.1, 79.1, 87.0, 63.1, 68.9, 76.5, 74.9, 81.0]),
    (0.75, [87.0, 78.8, 86.1, 62.5, 68.1, 75.2, 74.1, 80.5]),
    (0.80, [86.9, 78.4, 85.1, 61.7, 67.4, 73.8, 73.3, 80.1]),
    (0.85, [86.8, 78.0, 84.0, 61.0, 66.4, 72.0, 72.3, 79.5]),
    (0.90, [86.7, 77.6, 82.8, 60.0, 65.5, 69.9, 71.2, 79.0]),
    (0.95, [86.5, 77.2, 81.3, 59.0, 64.3, 67.7, 69.9, 78.2]),
    (1.00, [86.2, 76.8, 79.8, 57.9, 63.3, 65.4, 68.6, 77.4]),
]
best = {}
for j, name in enumerate(cols):
    m = max(row[j] for _, row in sweep)
    best[name] = [a for a, row in sweep if row[j] == m]
print("Best alpha values by column:", best)
common = set.intersection(*[set(v) for v in best.values()])
print("Alpha values attaining every column maximum simultaneously:", sorted(common))
'''

def run_script(src, name):
    p = ROOT / "analysis" / name
    p.write_text(src)
    r = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True)
    return r.stdout

out1 = run_script(SCRIPT1, "_check_alpha0.py")
out2 = run_script(SCRIPT2, "_check_optimal.py")
print("SCRIPT1 STDOUT:\n" + out1)
print("SCRIPT2 STDOUT:\n" + out2)

# --- Validate hardcoded data against parsed tables (builder only; not in submitted scripts) ---
def clean(s):
    m = re.match(r'\\dunderline\{1pt\}\{([0-9.]+)\}', s.strip())
    return float(m.group(1)) if m else float(s)
def load(tid):
    return json.load(open(ROOT / f"parsed/tables/{tid}.json"))
def alpha0_rows(tid):
    d = load(tid); sec = None; out = {}
    for row in d["rows"]:
        if row[0] in ("WiSE-FT, end-to-end", "WiSE-FT, linear classifier"):
            sec = row[0]
        elif sec and "alpha" in row[0]:
            a = float(re.search(r'(\d+\.\d+)', row[0]).group(1))
            if a == 0.0:
                out[sec] = [clean(c) for c in row[1:]]
    return out
t4 = alpha0_rows("table_4"); t5 = alpha0_rows("table_5")
assert t4["WiSE-FT, end-to-end"] == [76.6, 70.5, 89.0, 60.9, 68.5, 77.6, 73.3, 74.9], t4
assert t4["WiSE-FT, linear classifier"] == [76.6, 70.5, 89.0, 60.9, 69.1, 77.7, 73.4, 75.0]
assert t5["WiSE-FT, end-to-end"] == [68.3, 61.9, 77.6, 48.2, 53.0, 49.8, 58.1, 63.2]
assert t5["WiSE-FT, linear classifier"] == [68.4, 62.6, 77.6, 48.2, 53.8, 50.0, 58.4, 63.4]
# sweep in SCRIPT2 vs parsed table_4 E2E
ns = {}
exec(SCRIPT2, ns)
d4 = load("table_4"); sec = None; parsed = []
for row in d4["rows"]:
    if row[0] == "WiSE-FT, end-to-end": sec = True; continue
    if row[0] == "WiSE-FT, linear classifier": sec = False
    if sec and "alpha" in row[0]:
        a = float(re.search(r'(\d+\.\d+)', row[0]).group(1))
        parsed.append((a, [clean(c) for c in row[1:]]))
assert parsed == ns["sweep"], "sweep mismatch"
print("builder validation OK")

paper = (ROOT / "parsed/paper.md").read_text().splitlines()
def L(n): return paper[n-1]
# verify anchors are substrings of the cited lines
anchor_checks = [
    (834, r"Note that $\alpha{=}0.0$ corresponds to the zero-shot model, while $\alpha=1.0$ corresponds to standard fine-tuning."),
    (885, r"Note that $\alpha{=}0.0$ corresponds to the zero-shot model, while $\alpha=1.0$ corresponds to standard fine-tuning."),
    (794, r"For optimal $\alpha$, we choose the single mixing coefficient that maximizes the column."),
]
for ln, q in anchor_checks:
    assert q in L(ln), (ln, q, L(ln))

ticket1 = {
    "violation_type": "code_table_mismatch",
    "severity": "low",
    "title": "Same zero-shot starting point reported with different accuracies in the two appendix sweeps",
    "summary": (
        "In the appendix sweep tables for CLIP ViT-L/14@336px and for CLIP ViT-B/16, both the end-to-end section and the "
        "linear-classifier section state that a mixing value of 0 corresponds to the zero-shot model. The pseudocode for "
        "WiSE-FT also returns exactly the starting weights when the mixing value is 0, whichever fine-tuning method was used. "
        "Yet the two alpha=0 rows in each sweep table are different numbers for the same starting model: for the larger model, "
        "ObjectNet is 68.5 in one row and 69.1 in the other and the five-shift average is 73.3 versus 73.4; for the smaller "
        "model, ImageNet-V2 is 61.9 versus 62.6, ObjectNet is 53.0 versus 53.8 and the five-shift average is 58.1 versus 58.4. "
        "The zero-shot (PyTorch) row in Table 1 matches the linear-classifier alpha=0 row, not the end-to-end row. The paper gives "
        "no explanation for evaluating the same starting model twice with different results (for example different prompts or image "
        "pre-processing). This does not affect the headline comparison between the fixed mixing value 0.5 and standard fine-tuning, "
        "because both of those numbers come from the same end-to-end sweep, but it means gains measured against the zero-shot model "
        "differ by up to 0.8 percentage points depending on which starting row a reader uses."
    ),
    "headline": "The untuned starting model gets two different scorecards",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        {"exact_quote": r"Note that $\alpha{=}0.0$ corresponds to the zero-shot model, while $\alpha=1.0$ corresponds to standard fine-tuning.",
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, caption",
         "source_kind": "table"},
        {"exact_quote": L(840),
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.00 row",
         "source_kind": "table"},
        {"exact_quote": L(862),
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, linear-classifier alpha=0.00 row",
         "source_kind": "table"},
        {"exact_quote": r"Note that $\alpha{=}0.0$ corresponds to the zero-shot model, while $\alpha=1.0$ corresponds to standard fine-tuning.",
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, caption",
         "source_kind": "table"},
        {"exact_quote": L(891),
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, end-to-end alpha=0.00 row",
         "source_kind": "table"},
        {"exact_quote": L(913),
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-B/16, linear-classifier alpha=0.00 row",
         "source_kind": "table"},
        {"exact_quote": L(802),
         "location": "Results, Main results, Table 1, Zero-shot (PyTorch) row",
         "source_kind": "table"},
        {"exact_quote": L(408),
         "location": "Appendix, Pseudocode for WiSE-FT, interpolation expression",
         "source_kind": "appendix"},
    ],
    "math_or_logic_trace": (
        "At mixing value 0 the pseudocode expression (1-alpha)*theta_0 + alpha*theta_1 reduces to theta_0, the starting "
        "weights, for both fine-tuning methods, so the alpha=0 accuracy vector should be the same in both sections of each "
        "sweep table. Subtracting the transcribed rows gives, for CLIP ViT-L/14@336px, differences of 0.0 on ImageNet, "
        "ImageNet-V2, ImageNet-R and ImageNet-Sketch but +0.6 on ObjectNet, +0.1 on ImageNet-A, +0.1 on the five-shift average "
        "and +0.1 on the combined average; for CLIP ViT-B/16 the differences reach +0.7 on ImageNet-V2 and +0.8 on ObjectNet. "
        "The Table 1 zero-shot (PyTorch) row is identical to the linear-classifier alpha=0 row. Either the same model was "
        "evaluated under two undisclosed settings, or some alpha=0 entries were transcribed from a different evaluation; "
        "the paper does not say which."
    ),
    "verification_script": SCRIPT1,
    "verification_stdout": out1,
}

ticket2 = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Main-table optimal row combines best values from different mixing settings, so no single model attains it",
    "summary": (
        "Table 1 presents an 'optimal alpha' row for each fine-tuning method. The caption notes that the best mixing value is "
        "chosen column by column, but the entries are still shown as one row labelled with a single optimal value, and the "
        "row's own average columns do not equal the averages of the entries displayed in that row. For the end-to-end optimal "
        "row, the five displayed shift accuracies average to 77.58, not the reported 77.4, and averaging the displayed ImageNet "
        "value with the reported shift average gives 82.25, not the reported 81.9; the linear-classifier optimal row has the "
        "same problem (76.02 versus 75.9, and 80.6 versus 80.2). The appendix sweep shows why: the best ImageNet value (87.1) "
        "occurs at mixing values 0.60 to 0.70, the best five-shift average (77.4) at 0.35, and the best combined average (81.9) "
        "at 0.45, so no single interpolated model achieves the whole row at once. This does not affect the fixed mixing value "
        "0.5 results or the combined-average gaps reported in the mixing-coefficient appendix, which we verified from the "
        "sweeps, but a reader who cites the optimal row as one achievable model would overstate simultaneous performance."
    ),
    "headline": "The 'best possible' row in the main table cannot be achieved by any single model",
    "impact_tier": "minor",
    "claim_ids": ["C1", "C5"],
    "direction": "weakens",
    "anchors": [
        {"exact_quote": r"For optimal $\alpha$, we choose the single mixing coefficient that maximizes the column.",
         "location": "Results, Main results, Table 1, caption",
         "source_kind": "table"},
        {"exact_quote": r"Avg shifts displays the mean performance among the five distribution shifts, while Avg reference, shifts shows the average of ImageNet (reference) and Avg shifts.",
         "location": "Results, Main results, Table 1, caption",
         "source_kind": "table"},
        {"exact_quote": L(809),
         "location": "Results, Main results, Table 1, WiSE-FT end-to-end optimal-alpha row",
         "source_kind": "table"},
        {"exact_quote": L(807),
         "location": "Results, Main results, Table 1, WiSE-FT linear-classifier optimal-alpha row",
         "source_kind": "table"},
        {"exact_quote": L(847),
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.35 row (best five-shift average)",
         "source_kind": "table"},
        {"exact_quote": L(849),
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.45 row (best combined average)",
         "source_kind": "table"},
        {"exact_quote": L(852),
         "location": "Appendix, Breakdown of CLIP experiments on ImageNet, sweep table for CLIP ViT-L/14@336px, end-to-end alpha=0.60 row (best ImageNet value)",
         "source_kind": "table"},
    ],
    "math_or_logic_trace": (
        "Recomputing the row averages from the displayed Table 1 entries: end-to-end optimal shifts "
        "(79.5+90.3+65.0+72.1+81.0)/5 = 77.58, but the row reports 77.4; (87.1+77.4)/2 = 82.25, but the row reports 81.9. "
        "Linear-classifier optimal: (76.9+89.8+63.0+70.7+79.7)/5 = 76.02 versus reported 75.9; (85.3+75.9)/2 = 80.6 versus "
        "reported 80.2. These gaps (0.12 to 0.40) exceed the at most 0.05 rounding slack seen in every attainable sweep row, "
        "because each entry in the optimal rows is the maximum of its own column at a different mixing value. Scanning all 21 "
        "end-to-end sweep rows confirms the column maxima occur at mixing values 0.60-0.70 (ImageNet), 0.50 (ImageNet-V2), "
        "0.20-0.30 (ImageNet-R), 0.35-0.40 (ImageNet-Sketch), 0.25-0.30 (ObjectNet), 0.25-0.35 (ImageNet-A), 0.35 (five-shift "
        "average) and 0.45 (combined average), with no mixing value attaining all of them."
    ),
    "verification_script": SCRIPT2,
    "verification_stdout": out2,
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the headline Table 1 gains from the displayed values: end-to-end WiSE-FT at mixing value 0.5 versus standard end-to-end fine-tuning is 76.9 - 68.6 = 8.3 percentage points on the five-shift average and 86.8 - 86.2 = 0.6 points on ImageNet, and it also exceeds the zero-shot (PyTorch) row (73.4 shifts, 76.6 ImageNet) and the earlier fine-tuned linear classifier row (71.8 shifts); all match the paper's main-results claim.",
        "Recomputed every five-shift average and combined average in Table 1 and in both appendix sweep tables (CLIP ViT-L/14@336px and ViT-B/16, all mixing values): every attainable-model row matches its displayed entries within 0.05 percentage points of rounding; the only exceptions are the two per-column optimal rows in Table 1 (see ticket).",
        "Recomputed all 32 differences in the mixing-coefficient appendix table (best mixing value minus fixed 0.5, for both backbones and both fine-tuning methods, across all eight columns) directly from the appendix sweep tables: every value matches, including the combined-average gaps of 0.0, 0.2, 0.1 and 0.4 percentage points behind the recommendation of the fixed value 0.5, and the five-shift-average gaps of 0.5, 0.1, 0.5 and 0.0.",
        "Checked every underlined column maximum in both appendix sweep tables and every entry of the Table 1 optimal rows against the maxima of the corresponding sweep columns: all agree, which confirms the optimal rows are column-by-column maxima rather than attainable models.",
        "Checked the interpolation pattern in the sweep tables: for end-to-end fine-tuning of both backbones, the fixed value 0.5 exceeds both the zero-shot and fine-tuned endpoints on every column, and at every mixing value and on every dataset the interpolated accuracy is at least the linear interpolation of the two endpoint accuracies (no violations beyond 0.05 rounding), supporting the stated frontier pattern for the end-to-end case; for linear-classifier fine-tuning the fixed value 0.5 improves all five shifts over fine-tuning but lowers ImageNet accuracy, as the tables themselves show.",
        "Checked cross-table consistency of the fixed-0.5 rows, the fine-tuned endpoints (mixing value 1.0) and the zero-shot row between Table 1 and the appendix sweeps: the 0.5 and 1.0 rows match exactly for CLIP ViT-L/14@336px; the zero-shot row matches only the linear-classifier sweep (see ticket).",
        "Inspected the hyperparameter-brittleness statements tied to the learning-rate/epoch figure: they are figure-based with no underlying numeric table in the paper, so the specific 5 and 8 percentage-point statements could not be recomputed from tabulated data; nothing in the tabulated sweeps contradicts them, and no ticket was opened on figure-only evidence.",
        "Reviewed the deterministic forensics summary (no flags) and confirmed it does not cover the two presentation inconsistencies above, which were verified by the standalone scripts attached to the tickets.",
    ],
}
OUT.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print("wrote", OUT)
