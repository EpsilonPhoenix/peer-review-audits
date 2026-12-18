# Values hardcoded from the supplement table "3D object detection AP on KITTI val set"
# (bird's-eye-view proposals), Ours (Frustum) and Ours (Frustum + BV) rows.
frustum = {"Easy": 83.76, "Moderate": 70.92, "Hard": 63.65}
combined = {"Easy": 83.76, "Moderate": 70.91, "Hard": 67.47}
diffs = {}
for level in ["Easy", "Moderate", "Hard"]:
    diffs[level] = round(combined[level] - frustum[level], 2)
    print(level, "combined - frustum =", diffs[level])
mean_diff = round(sum(diffs.values()) / 3, 2)
print("mean difference across Easy/Moderate/Hard =", mean_diff)
print("relative Hard gain percent =", round((combined["Hard"] - frustum["Hard"]) / frustum["Hard"] * 100, 2))
