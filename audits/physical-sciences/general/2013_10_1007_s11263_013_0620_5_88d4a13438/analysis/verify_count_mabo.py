# Numbers hard-coded from Table 5 and the Figure 9 upper-bound experiment,
# both described as the full Quality set on Pascal VOC 2007 TEST.
table5_mabo = 0.879
figure9_mabo = 0.883
ss_count = 10097
gt_augmented_count = 10079
print(f"Figure 9 MABO minus Table 5 MABO: {round(figure9_mabo - table5_mabo, 3)}")
print(f"selective-search count minus ground-truth-augmented count: {ss_count - gt_augmented_count}")
print(f"ground-truth-augmented count minus selective-search count: {gt_augmented_count - ss_count}")
