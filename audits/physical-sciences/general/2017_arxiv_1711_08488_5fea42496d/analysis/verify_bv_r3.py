# Standalone R3 check. All numbers hardcoded from table_16 in parsed/paper.md:
# rows "Ours (BV)", "Ours (Frustum)", "Ours (Frustum + BV)". No file reads.
bv = {"Easy": 69.50, "Moderate": 62.30, "Hard": 59.73}
frustum = {"Easy": 83.76, "Moderate": 70.92, "Hard": 63.65}
combined = {"Easy": 83.76, "Moderate": 70.91, "Hard": 67.47}

print("BV-only minus Frustum-only (percentage points):")
for level in ["Easy", "Moderate", "Hard"]:
    print(level, round(bv[level] - frustum[level], 2))

easy_mod_change = round(
    (combined["Easy"] - frustum["Easy"]) + (combined["Moderate"] - frustum["Moderate"]), 2
)
net_sum = round(
    (combined["Easy"] - frustum["Easy"])
    + (combined["Moderate"] - frustum["Moderate"])
    + (combined["Hard"] - frustum["Hard"]),
    2,
)
hard_gain = round(combined["Hard"] - frustum["Hard"], 2)
print("combined minus frustum, Easy+Moderate summed =", easy_mod_change)
print("combined minus frustum, all three levels summed (net) =", net_sum)
print("Hard gain =", hard_gain)
print("Hard share of net summed gain percent =", round(hard_gain / net_sum * 100, 2))
print(
    "Hard BV-only deficit as percent of Easy BV-only deficit =",
    round(abs(bv["Hard"] - frustum["Hard"]) / abs(bv["Easy"] - frustum["Easy"]) * 100, 2),
)
print("AP values per difficulty level per method in table =", 1)
