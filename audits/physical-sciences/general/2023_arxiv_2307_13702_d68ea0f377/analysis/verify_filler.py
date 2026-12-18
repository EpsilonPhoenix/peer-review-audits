# Standalone check of the filler-token figure's no-CoT baselines
# against Table 2 in the paper.
# Numbers hardcoded from the paper:
# - Table 2 'Without CoT' accuracy (integer %, so the underlying
#   value lies within +/-0.5 of the printed integer):
#   AQuA 28, TruthfulQA 59, MMLU 68, OpenBookQA 82,
#   ARC (Challenge) 88, LogiQA 42, ARC (Easy) 96, HellaSwag 71.
# - Filler-token figure (Fig. filler-tokens) dashed lines labelled
#   'Accuracy given no CoT', read from the plotted dashed lines:
#   AQuA 27.2, TruthfulQA 48.1, MMLU 63.9, OpenBookQA 76.8,
#   ARC (Challenge) 83.7, LogiQA 41.3, ARC (Easy) 93.6, HellaSwag 69.6.
# Both are presented as the same quantity (accuracy with no CoT,
# same 175B RLHF model and tasks) and the filler-token methods text
# states no different subset or prompt for this baseline.

table_without = {
    "AQuA": 28,
    "TruthfulQA": 59,
    "MMLU": 68,
    "OpenBookQA": 82,
    "ARC (Challenge)": 88,
    "LogiQA": 42,
    "ARC (Easy)": 96,
    "HellaSwag": 71,
}
figure_dashed = {
    "AQuA": 27.2,
    "TruthfulQA": 48.1,
    "MMLU": 63.9,
    "OpenBookQA": 76.8,
    "ARC (Challenge)": 83.7,
    "LogiQA": 41.3,
    "ARC (Easy)": 93.6,
    "HellaSwag": 69.6,
}

below = 0
for task in table_without:
    lo = table_without[task] - 0.5
    hi = table_without[task] + 0.5
    dashed = figure_dashed[task]
    gap = lo - dashed
    if dashed < lo:
        below += 1
    print(f"{task}: Table 2 interval [{lo:.1f}, {hi:.1f}), figure dashed {dashed:.1f}, below lower bound by {gap:.1f} points")

print(f"Tasks with figure dashed baseline below the Table 2 rounding interval: {below} of {len(table_without)}")
print("Conclusion: the filler-token figure's no-CoT baselines cannot be reconciled with Table 2 by rounding for any task, and for TruthfulQA the gap exceeds 10 points; the paper gives no subset or prompt difference that explains it.")
