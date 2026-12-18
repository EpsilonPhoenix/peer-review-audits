# Numbers hard-coded from the Figure 9 upper-bound experiment:
# selective search only 0.360 MAP, selective search plus ground truth 0.377 MAP,
# ground-truth boxes alone 0.592 MAP.
ss_map = 0.360
gt_augmented_map = 0.377
gt_only_map = 0.592
print(f"ground-truth-augmented minus selective-search MAP: {round(gt_augmented_map - ss_map, 3)}")
print(f"ground-truth-only minus selective-search MAP: {round(gt_only_map - ss_map, 3)}")
print(f"ground-truth-only minus ground-truth-augmented MAP: {round(gt_only_map - gt_augmented_map, 3)}")
print(f"selective-search MAP as percentage of ground-truth-only MAP: {round(100 * ss_map / gt_only_map, 1)}")
