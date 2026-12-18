# Standalone check of Table 5 (5-datasets ablations) and its missing variability.
# Table 5 numbers hardcoded: full ("none") 81.14 acc / 4.64 forgetting;
# w/o prompt pool 51.96 / 26.60; w/o key-value pair 58.33 / 20.45;
# w/o diversified selection 62.26 / 17.84. Table 5 reports no SDs and no run count.
# For reference, Table 1 reports the same full model on 5-datasets as
# 81.14 +/- 0.93 accuracy and 4.64 +/- 0.52 forgetting.
full_acc, full_forg = 81.14, 4.64
full_acc_sd, full_forg_sd = 0.93, 0.52  # Table 1, same full model; not carried into Table 5
rows = [
    ("w/o prompt pool", 51.96, 26.60),
    ("w/o key-value pair", 58.33, 20.45),
    ("w/o diversified selection", 62.26, 17.84),
]
print(f"Full model (Table 5 'none'): acc={full_acc:.2f}, forgetting={full_forg:.2f}; "
      f"Table 1 SDs for same model: acc_sd={full_acc_sd:.2f}, forg_sd={full_forg_sd:.2f}")
print("Ablated-row SDs in Table 5: None (no +/- values and no run count reported)")
for name, acc, forg in rows:
    drop = full_acc - acc
    rise = forg - full_forg
    print(f"{name}: acc drop={drop:.2f} points ({drop / full_acc_sd:.1f}x the full-model acc SD), "
          f"forgetting rise={rise:.2f} points ({rise / full_forg_sd:.1f}x the full-model forgetting SD)")
print("Conclusion: drops are 18.88-29.18 points, large next to the full model's SD, "
      "but Table 5 itself gives no SD or run count for the ablated variants, "
      "so the text's word 'significant' cannot be statistically checked from Table 5 alone.")
