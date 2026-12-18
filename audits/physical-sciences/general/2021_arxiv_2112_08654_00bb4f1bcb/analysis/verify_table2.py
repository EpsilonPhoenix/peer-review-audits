# Standalone check of Table 2 (Split CIFAR-100), architecture-based comparison.
# Numbers hardcoded from Table 2 of the paper:
# ResNet18 upper bound 80.41; SupSup 28.34 (Diff 52.07); DualNet 40.14 (Diff 40.27);
# ViT-B/16 upper bound 90.85; L2P 83.83 (Diff 7.02).
resnet_ub = 80.41
supsup = 28.34
dualnet = 40.14
vit_ub = 90.85
l2p = 83.83

print(f"Diff arithmetic: SupSup={resnet_ub - supsup:.2f} (table 52.07), "
      f"DualNet={resnet_ub - dualnet:.2f} (table 40.27), L2P={vit_ub - l2p:.2f} (table 7.02)")
print(f"Ceiling gap between backbones (ViT UB - ResNet UB) = {vit_ub - resnet_ub:.2f} points")
print(f"L2P absolute accuracy minus ResNet18 ceiling = {l2p - resnet_ub:.2f} points")
print(f"Absolute accuracy gaps: L2P-SupSup={l2p - supsup:.2f}, L2P-DualNet={l2p - dualnet:.2f}")
print(f"Diff gaps: SupSup Diff - L2P Diff={52.07 - 7.02:.2f}, DualNet Diff - L2P Diff={40.27 - 7.02:.2f}")
print(f"Diff as multiple of L2P Diff: SupSup={52.07 / 7.02:.2f}x, DualNet={40.27 / 7.02:.2f}x")
sup_err_mult = (100 - supsup) / (100 - resnet_ub)
dual_err_mult = (100 - dualnet) / (100 - resnet_ub)
l2p_err_mult = (100 - l2p) / (100 - vit_ub)
print(f"Error as multiple of own ceiling error: SupSup={sup_err_mult:.2f}x, "
      f"DualNet={dual_err_mult:.2f}x, L2P={l2p_err_mult:.2f}x")
print(f"Same multiples relative to L2P: SupSup={sup_err_mult / l2p_err_mult:.2f}x, "
      f"DualNet={dual_err_mult / l2p_err_mult:.2f}x")
print("Conclusion: Diff arithmetic is correct and the ordering does not change, "
      "but the margin shrinks from 5.7-7.4x (Diff) to 1.7-2.1x (ceiling-error multiple), "
      "and no method is run on the other backbone, so method and backbone effects are confounded.")
