# Table 3 hardcoded: CIFAR Pre-T 86.51/5.16 vs Pro-T 83.81/5.94; ImageNet-R Pre-T 68.13/4.68 vs Pro-T 64.99/6.81
print(f"CIFAR_acc_gain_PreT={86.51-83.81:.2f} forgetting_gain={5.94-5.16:.2f}")
print(f"ImageNetR_acc_gain_PreT={68.13-64.99:.2f} forgetting_gain={6.81-4.68:.2f}")
# Validation size: 20% of 24000 Split ImageNet-R training images; E-search best vs all-layers margin 0.03 points from Table 4
val_n = int(0.20*24000)
margin = 67.12-67.09
print(f"validation_n={val_n} margin_points={margin:.2f} approx_images={margin/100*val_n:.2f}")
# Joint contiguous ranges in 12 layers: 78 per prompt type, 78*78 joint; paper search is sequential (appendix says not exhaustive)
ranges = 12*13//2
print(f"contiguous_ranges_per_type={ranges} joint_combos={ranges*ranges}")
print(f"prompt_length_grid_combos={4*4}")
