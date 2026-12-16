from decimal import Decimal

# ResNeXt Table 7 (hardcoded from the paper): Wide ResNet 36.5M, ResNeXt-29 8x64d 34.4M
wrn_table_10 = Decimal("4.17")
wrn_table_100 = Decimal("20.50")
resnext_10 = Decimal("3.65")
resnext_100 = Decimal("17.77")

# Wide ResNet WRN-28-10 (36.5M), arXiv:1605.07146v2 (Nov 2016), hardcoded:
# Table 5, moderate augmentation, mean/std normalization, no dropout: 4.00 / 19.25
wrn_nodrop_10 = Decimal("4.00")
wrn_nodrop_100 = Decimal("19.25")
# Table 6, same protocol with dropout (best published for this model): 3.89 / 18.85
wrn_drop_10 = Decimal("3.89")
wrn_drop_100 = Decimal("18.85")

print("Claimed gap vs table comparator, CIFAR-10:", wrn_table_10 - resnext_10)
print("Claimed gap vs table comparator, CIFAR-100:", wrn_table_100 - resnext_100)
print("Gap vs same-protocol no-dropout Wide ResNet, CIFAR-10:", wrn_nodrop_10 - resnext_10)
print("Gap vs same-protocol no-dropout Wide ResNet, CIFAR-100:", wrn_nodrop_100 - resnext_100)
print("Gap overstatement, CIFAR-10:", (wrn_table_10 - resnext_10) - (wrn_nodrop_10 - resnext_10))
print("Gap overstatement, CIFAR-100:", (wrn_table_100 - resnext_100) - (wrn_nodrop_100 - resnext_100))
print("Gap vs best published Wide ResNet (dropout), CIFAR-10:", wrn_drop_10 - resnext_10)
print("Gap vs best published Wide ResNet (dropout), CIFAR-100:", wrn_drop_100 - resnext_100)
print("ResNeXt still lower error than best published Wide ResNet:", resnext_10 < wrn_drop_10 and resnext_100 < wrn_drop_100)
