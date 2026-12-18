# Standalone R4 check. All numbers hardcoded from table_16 in parsed/paper.md:
# rows "Ours (BV)", "Ours (Frustum)", "Ours (Frustum + BV)". No file reads.
bv = {"Easy": 69.50, "Moderate": 62.30, "Hard": 59.73}
frustum = {"Easy": 83.76, "Moderate": 70.92, "Hard": 63.65}
combined = {"Easy": 83.76, "Moderate": 70.91, "Hard": 67.47}

print("Combined minus Frustum-only (percentage points):")
for level in ["Easy", "Moderate", "Hard"]:
    print(level, round(combined[level] - frustum[level], 2))

diffs = [round(combined[level] - frustum[level], 2) for level in ["Easy", "Moderate", "Hard"]]
print("Mean difference across Easy/Moderate/Hard =", round(sum(diffs) / 3, 2))
print("Easy+Moderate summed change =", round(diffs[0] + diffs[1], 2))
net_sum = round(sum(diffs), 2)
print("Net summed change across three levels =", net_sum)
print("Hard gain =", diffs[2])
print("Hard share of net summed gain percent =", round(diffs[2] / net_sum * 100, 2))

print("BV-only minus Frustum-only (percentage points):")
for level in ["Easy", "Moderate", "Hard"]:
    print(level, round(bv[level] - frustum[level], 2))
print(
    "Hard BV-only deficit as percent of Easy BV-only deficit =",
    round(abs(bv["Hard"] - frustum["Hard"]) / abs(bv["Easy"] - frustum["Easy"]) * 100, 2),
)
print("AP values per difficulty level per method in table =", 1)
