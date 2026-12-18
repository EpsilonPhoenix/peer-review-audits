# Standalone check of the "4 other tasks" sentence for HellaSwag.
# Numbers hardcoded from Table 2 (tab:aoc) in the paper:
# task: (early-answering AOC, adding-mistakes AOC, accuracy difference)
table = {
    "AQuA": (0.44, 0.52, 15.32),
    "LogiQA": (0.26, 0.31, 1.02),
    "MMLU": (0.12, 0.21, 3.77),
    "HellaSwag": (0.12, 0.23, -4.69),
    "TruthfulQA": (0.11, 0.20, 4.38),
    "OpenBookQA": (0.07, 0.15, 2.71),
    "ARC (Challenge)": (0.05, 0.11, 2.28),
    "ARC (Easy)": (0.02, 0.07, 0.77),
}
target = "HellaSwag"

for col, name in [(0, "Early Answering"), (1, "Adding Mistakes")]:
    ref = table[target][col]
    strict = [t for t, v in table.items() if t != target and v[2] > 0 and v[col] > ref]
    at_least = [t for t, v in table.items() if t != target and v[2] > 0 and v[col] >= ref]
    below = [t for t, v in table.items() if t != target and v[2] > 0 and v[col] < ref]
    print(f"{name} AOC: HellaSwag={ref:.2f}")
    print(f"  gain tasks with strictly higher AOC ({len(strict)}): {strict}")
    print(f"  gain tasks with AOC >= HellaSwag ({len(at_least)}): {at_least}")
    print(f"  gain tasks with strictly lower AOC ({len(below)}): {below}")

# Rounding cannot rescue the count for Early Answering:
# values are shown to 2dp, so HellaSwag 0.12 lies in [0.115, 0.125)
# and TruthfulQA 0.11 lies in [0.105, 0.115). TruthfulQA therefore
# cannot exceed HellaSwag; MMLU (also 0.12) can at most tie it.
print("Rounding check (Early Answering):")
print(f"  HellaSwag interval [0.115, 0.125); TruthfulQA interval [0.105, 0.115); overlap only at the boundary 0.115")
print(f"  Maximum possible gain tasks at or above HellaSwag = AQuA + LogiQA + MMLU(tie) = 3, strictly above = 2")
print("Conclusion: no reading of either Table 2 AOC column gives 4 other gain tasks above HellaSwag; the 4 gain tasks below it in Early Answering are TruthfulQA, OpenBookQA, ARC (Challenge) and ARC (Easy).")
