# Verify key numerical claims from He et al. "Deep Residual Learning for Image Recognition" (CVPR 2016)
# All numbers hardcoded from the paper's tables/text.

# Table 2 (ImageNet val top-1 error %, 10-crop): plain-18 27.94, plain-34 28.54, ResNet-18 27.88, ResNet-34 25.03
plain18, plain34 = 27.94, 28.54
res18, res34 = 27.88, 25.03

# Claim: "34-layer ResNet is better than the 18-layer ResNet (by 2.8%)" (Sec 4.1)
diff_res34_vs_res18 = res18 - res34
print(f"ResNet-18 minus ResNet-34 = {diff_res34_vs_res18:.2f} percentage points (paper states 2.8%)")

# Claim: "34-layer ResNet reduces the top-1 error by 3.5%" vs plain-34 (Sec 4.1)
diff_plain34_vs_res34 = plain34 - res34
print(f"Plain-34 minus ResNet-34 = {diff_plain34_vs_res34:.2f} percentage points (paper states 3.5%)")

# Degradation: plain-34 worse than plain-18
print(f"Plain-34 minus Plain-18 = {plain34 - plain18:.2f} pp (degradation)")

# Table 8 (COCO val): VGG-16 mAP@[.5,.95]=21.2, ResNet-101=27.2; mAP@.5 VGG=41.5 ResNet=48.4
vgg_coco_mAP = 21.2
res_coco_mAP = 27.2
vgg_coco_50 = 41.5
res_coco_50 = 48.4
abs_increase = res_coco_mAP - vgg_coco_mAP
rel_increase = abs_increase / vgg_coco_mAP * 100
abs_increase_50 = res_coco_50 - vgg_coco_50
rel_increase_50 = abs_increase_50 / vgg_coco_50 * 100
print(f"COCO mAP@[.5,.95] absolute increase = {abs_increase:.1f} pp (paper states 6.0%)")
print(f"COCO mAP@[.5,.95] relative improvement = {rel_increase:.2f}% (paper states 28%)")
print(f"COCO mAP@.5 absolute increase = {abs_increase_50:.1f} pp (paper states 6.9%)")
print(f"COCO mAP@.5 relative improvement = {rel_increase_50:.2f}%")

# Table 3/4 consistency check (same models, different eval protocols)
# Table 3 (10-crop): ResNet-34 B 24.52/7.46, ResNet-34 C 24.19/7.40, ResNet-50 22.85/6.71, ResNet-101 21.75/6.05, ResNet-152 21.43/5.71
# Table 4 (single-model, multi-scale): ResNet-34 B 21.84/5.71, ResNet-34 C 21.53/5.60, ResNet-50 20.74/5.25, ResNet-101 19.87/4.60, ResNet-152 19.38/4.49
table3 = {
    'ResNet-34 B': (24.52, 7.46),
    'ResNet-34 C': (24.19, 7.40),
    'ResNet-50': (22.85, 6.71),
    'ResNet-101': (21.75, 6.05),
    'ResNet-152': (21.43, 5.71),
}
table4 = {
    'ResNet-34 B': (21.84, 5.71),
    'ResNet-34 C': (21.53, 5.60),
    'ResNet-50': (20.74, 5.25),
    'ResNet-101': (19.87, 4.60),
    'ResNet-152': (19.38, 4.49),
}
print("\nTable 3 vs Table 4 (expect Table 4 better due to multi-scale eval):")
for m in table3:
    t3 = table3[m]
    t4 = table4[m]
    print(f"  {m}: top1 {t3[0]}->{t4[0]} (delta {t3[0]-t4[0]:.2f}), top5 {t3[1]}->{t4[1]} (delta {t3[1]-t4[1]:.2f})")

# FLOPs sanity: ResNet-152 11.3B < VGG-16/19 15.3/19.6B (paper states)
print(f"\nFLOPs: ResNet-152=11.3B, VGG-16=15.3B, VGG-19=19.6B; ResNet-152 lower? {11.3 < 15.3 < 19.6}")

# CIFAR layer count: 6n+2
for n, expected in [(3,20),(5,32),(7,44),(9,56),(18,110),(200,1202)]:
    print(f"CIFAR n={n} -> 6*n+2={6*n+2} (expected {expected})")
