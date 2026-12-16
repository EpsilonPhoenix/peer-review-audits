"""Independent quantitative audit of Mask R-CNN tables, text claims, and Cityscapes means."""
import json
from pathlib import Path
import numpy as np

WS = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1109_tpami_2018_2844175_c1785624c7")

print("=== 1. Check Table 2b deltas ===")
# softmax: 24.8, 44.1, 25.1; sigmoid: 30.3, 51.2, 31.5; reported deltas: +5.5, +7.1, +6.4
for name, s0, s1, rep in [("AP", 24.8, 30.3, 5.5), ("AP50", 44.1, 51.2, 7.1), ("AP75", 25.1, 31.5, 6.4)]:
    diff = round(s1 - s0, 2)
    print(f"Table 2b {name}: {s1} - {s0} = {diff} (reported +{rep}) -> match={diff == rep}")

print("\n=== 2. Check Table 2c (ResNet-50-C4 RoIAlign vs RoIPool/RoIWarp) ===")
# RoIPool max: 26.9, 48.8, 26.4
# RoIWarp max: 27.2, 49.2, 27.1; ave: 27.1, 48.9, 27.1
# RoIAlign max: 30.2, 51.0, 31.8; ave: 30.3, 51.2, 31.5
print(f"RoIAlign(ave) - RoIPool: AP={30.3-26.9:.1f} ({(30.3-26.9)/26.9*100:.1f}%), AP50={51.2-48.8:.1f}, AP75={31.5-26.4:.1f} ({(31.5-26.4)/26.4*100:.1f}%)")
print(f"RoIAlign(max) - RoIPool: AP={30.2-26.9:.1f}, AP50={51.0-48.8:.1f}, AP75={31.8-26.4:.1f}")

print("\n=== 3. Check Table 2d (ResNet-50-C5 stride 32) ===")
t2d = [
    ("AP", 23.6, 30.9, 7.3),
    ("AP50", 46.5, 51.8, 5.3),
    ("AP75", 21.6, 32.1, 10.5),
    ("APbb", 28.2, 34.0, 5.8),
    ("APbb50", 52.7, 55.3, 2.6),
    ("APbb75", 26.9, 36.4, 9.5),
]
for name, p, a, rep in t2d:
    diff = round(a - p, 2)
    rel = (a - p) / p * 100
    print(f"Table 2d {name}: {a} - {p} = {diff} (reported +{rep}), rel={rel:.2f}% -> match={diff == rep}")

print("\n=== 4. Check Table 2e (FCN vs MLP) ===")
print(f"FCN - MLP: AP={33.6-31.5:.1f} (text: 2.1)")

print("\n=== 5. Check Table 3 (COCO test-dev box AP) ===")
# Faster R-CNN w FPN [27]: 36.2
# Faster R-CNN, RoIAlign: 37.3
# Mask R-CNN R101-FPN: 38.2
# Mask R-CNN X101-FPN: 39.8
# Faster R-CNN w TDM [39]: 36.8
print(f"RoIAlign gain over [27]: {37.3 - 36.2:.1f} (caption: +1.1)")
print(f"Multitask gain: {38.2 - 37.3:.1f} (caption/text: +0.9)")
print(f"ResNeXt-101 gain: {39.8 - 38.2:.1f} (caption: +1.6)")
print(f"Margin X101-FPN over TDM [39]: {39.8 - 36.8:.1f} (text: 3.0)")
print(f"Box - Mask gap for X101-FPN (Table 3 vs Table 1): {39.8 - 37.1:.1f} (text: 2.7)")
print(f"Box - Mask gap for R101-FPN (Table 3 vs Table 1): {38.2 - 35.7:.1f}")

print("\n=== 6. Check Table 4 & 6 (Keypoints) ===")
print(f"Keypoint-only vs CMU-Pose+++: {62.7 - 61.8:.1f} (text: 0.9)")
print(f"RoIAlign vs RoIPool (Table 6): {64.2 - 59.8:.1f} (text: 4.4)")

print("\n=== 7. Check Table 7 (Cityscapes AP = mean of 8 classes?) ===")
cityscapes_rows = [
    ("InstanceCut", 13.0, [10.0, 8.0, 23.7, 14.0, 19.5, 15.2, 9.3, 4.7]),
    ("DWT",         15.6, [15.1, 11.7, 32.9, 17.1, 20.4, 15.0, 7.9, 4.9]),
    ("SAIS",        17.4, [14.6, 12.9, 35.7, 16.0, 23.2, 19.0, 10.3, 7.8]),
    ("DIN",         20.0, [16.5, 16.7, 25.7, 20.6, 30.0, 23.4, 17.1, 10.1]),
    ("SGN",         25.0, [21.8, 20.1, 39.4, 24.8, 33.2, 30.8, 17.7, 12.4]),
    ("Mask R-CNN fine", 26.2, [30.5, 23.7, 46.9, 22.8, 32.2, 18.6, 19.1, 16.0]),
    ("Mask R-CNN fine+COCO", 32.0, [34.8, 27.0, 49.1, 30.1, 40.9, 30.9, 24.1, 18.7]),
]
for name, ap, cls_aps in cityscapes_rows:
    m = np.mean(cls_aps)
    print(f"Cityscapes {name:22s}: reported AP={ap:4.1f}, mean(8 classes)={m:6.3f}, diff={ap - m:+.3f}")

print("\n=== 8. Check Cityscapes text relative improvements ===")
print(f"Mask R-CNN fine (26.2) vs DIN (20.0): {(26.2-20.0)/20.0*100:.1f}% (text: over 30%)")
print(f"Mask R-CNN fine (26.2) vs SAIS fine-only (17.4): {(26.2-17.4)/17.4*100:.1f}% (text: ~50%)")
print(f"Person 30.5 vs 21.8: {(30.5-21.8)/21.8*100:.1f}% (text: ~40%)")
print(f"Car 46.9 vs 39.4: {(46.9-39.4)/39.4*100:.1f}% (text: ~20%)")
print(f"Fine+COCO (32.0) vs fine (26.2): +{32.0-26.2:.1f} (text: almost a 6 point improvement)")
print(f"Cityscapes train instances per image (2975 images): person={17900/2975:.2f} (text: 6), car={26900/2975:.2f} (text: 9)")

print("\n=== 9. Check Table 8 (Appendix B Enhanced Detection) ===")
t8 = [
    ("original baseline", 36.7, 39.6),
    ("+ updated baseline", 37.0, 40.5),
    ("+ e2e training", 37.6, 41.7),
    ("+ ImageNet-5k", 38.6, 42.7),
    ("+ train-time augm.", 39.2, 43.5),
    ("+ deeper", 39.7, 44.1),
    ("+ Non-local", 40.3, 45.0),
    ("+ test-time augm.", 41.8, 47.3),
]
print(f"Total mask AP gain: {t8[-1][1]-t8[0][1]:.1f} (text: 5.1)")
print(f"Total box AP gain:  {t8[-1][2]-t8[0][2]:.1f} (text: 7.7)")
for i in range(1, len(t8)):
    dm = round(t8[i][1] - t8[i-1][1], 2)
    db = round(t8[i][2] - t8[i-1][2], 2)
    print(f"  {t8[i][0]:20s}: dMask={dm:+.1f}, dBox={db:+.1f}")

print("\n=== 10. Check Table 9 (Appendix B Enhanced Keypoints) ===")
t9 = [
    ("original baseline", 64.2),
    ("+ updated baseline", 65.1),
    ("+ deeper", 66.1),
    ("+ ResNeXt", 67.3),
    ("+ data distillation", 69.1),
    ("+ test-time augm.", 70.4),
]
for i in range(1, len(t9)):
    dk = round(t9[i][1] - t9[i-1][1], 2)
    print(f"  {t9[i][0]:22s}: dAPkp={dk:+.1f}")

print("\n=== 11. Check Timing Arithmetic ===")
# 160k iterations * 0.72s per 16-image mini-batch = ? hours
hours_160k = 160000 * 0.72 / 3600
print(f"160k * 0.72s = {hours_160k:.2f} hours (text: 32 hours for ResNet-50-FPN)")
print(f"Inference 195ms GPU + 15ms CPU = 210ms -> {1000/210:.2f} fps; GPU-only 195ms -> {1000/195:.2f} fps (text: ~5 fps)")
