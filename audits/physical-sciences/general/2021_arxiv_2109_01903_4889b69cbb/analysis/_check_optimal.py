# Optimal-alpha rows from the main-results Table 1, and the full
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
