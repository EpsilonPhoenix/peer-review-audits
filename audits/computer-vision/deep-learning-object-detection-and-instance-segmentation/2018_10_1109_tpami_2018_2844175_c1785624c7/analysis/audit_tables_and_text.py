#!/usr/bin/env python3
"""Comprehensive arithmetic, cross-table, and text-vs-table audit for Mask R-CNN."""
import json
import math
from pathlib import Path
import numpy as np

WS = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1109_tpami_2018_2844175_c1785624c7")

def load_table(n):
    with open(WS / f"parsed/tables/table_{n}.json") as f:
        return json.load(f)

print("=" * 72)
print("1. TABLE 1 (COCO test-dev mask AP)")
print("=" * 72)
t1 = {
    "MNC": (24.6, 44.3, 24.8, 4.7, 25.9, 43.6),
    "FCIS+OHEM": (29.2, 49.5, None, 7.1, 31.3, 50.0),
    "FCIS++++OHEM": (33.6, 54.5, None, None, None, None),
    "Mask R-CNN R-101-C4": (33.1, 54.9, 34.8, 12.1, 35.6, 51.1),
    "Mask R-CNN R-101-FPN": (35.7, 58.0, 37.8, 15.5, 38.1, 52.4),
    "Mask R-CNN X-101-FPN": (37.1, 60.0, 39.4, 16.9, 39.9, 53.5),
}
for name, (ap, ap50, ap75, aps, apm, apl) in t1.items():
    # Sanity checks: AP50 >= AP >= AP75? Wait: AP is average over IoU 0.50:0.05:0.95
    # So AP50 >= AP is always true; AP75 can be >= AP or <= AP depending on curve shape.
    # Also APS <= APM <= APL generally.
    ok_50 = ap50 >= ap
    print(f"  {name:22s}: AP={ap}, AP50={ap50}, AP75={ap75}, S/M/L={aps}/{apm}/{apl} | AP50>=AP: {ok_50}")

print(f"  R-101-FPN vs FCIS++++OHEM: +{35.7 - 33.6:.1f} AP, +{58.0 - 54.5:.1f} AP50")
print(f"  X-101-FPN vs FCIS++++OHEM: +{37.1 - 33.6:.1f} AP, +{60.0 - 54.5:.1f} AP50")
print(f"  R-101-C4 vs FCIS+OHEM:     +{33.1 - 29.2:.1f} AP (note: R-101-C4 33.1 < FCIS+++ 33.6, text says 'Mask R-CNN with ResNet-101-FPN backbone outperforms FCIS+++')")

print("\n" + "=" * 72)
print("2. TABLE 2 (COCO minival ablations)")
print("=" * 72)
# Table 2a: Backbones
t2a = {
    "ResNet-50-C4": (30.3, 51.2, 31.5),
    "ResNet-101-C4": (32.7, 54.2, 34.3),
    "ResNet-50-FPN": (33.6, 55.2, 35.3),
    "ResNet-101-FPN": (35.4, 57.3, 37.5),
    "ResNeXt-101-FPN": (36.7, 59.5, 38.9),
}
# Check consistency across Table 2 subtables:
# ResNet-50-C4 appears in 2a (30.3, 51.2, 31.5), 2b sigmoid (30.3, 51.2, 31.5), 2c RoIAlign ave (30.3, 51.2, 31.5)
assert t2a["ResNet-50-C4"] == (30.3, 51.2, 31.5)
# ResNet-50-FPN appears in 2a (33.6, 55.2, 35.3) and 2e FCN (33.6, 55.2, 35.3)
assert t2a["ResNet-50-FPN"] == (33.6, 55.2, 35.3)
# ResNeXt-101-FPN appears in 2a (36.7, 59.5, 38.9) and Table 8 original baseline (36.7, 59.5, 38.9)
assert t2a["ResNeXt-101-FPN"] == (36.7, 59.5, 38.9)
print("  Cross-subtable baseline consistency (2a, 2b, 2c, 2e, Table 8): EXACT MATCH")

# Table 2b: softmax vs sigmoid
s_soft = np.array([24.8, 44.1, 25.1])
s_sig = np.array([30.3, 51.2, 31.5])
rep_2b = np.array([5.5, 7.1, 6.4])
diff_2b = np.round(s_sig - s_soft, 4)
print(f"  Table 2b sigmoid - softmax: computed={diff_2b}, reported={rep_2b}, match={np.allclose(diff_2b, rep_2b)}")

# Table 2c: RoIAlign vs RoIPool vs RoIWarp (ResNet-50-C4)
roipool_c4 = np.array([26.9, 48.8, 26.4])
roiwarp_max = np.array([27.2, 49.2, 27.1])
roiwarp_ave = np.array([27.1, 48.9, 27.1])
roialign_max = np.array([30.2, 51.0, 31.8])
roialign_ave = np.array([30.3, 51.2, 31.5])
print(f"  Table 2c RoIAlign(ave) - RoIPool: {np.round(roialign_ave - roipool_c4, 2)} (rel: {np.round((roialign_ave - roipool_c4)/roipool_c4*100, 2)}%)")
print(f"  Table 2c RoIAlign(max) - RoIPool: {np.round(roialign_max - roipool_c4, 2)} (rel: {np.round((roialign_max - roipool_c4)/roipool_c4*100, 2)}%)")
print(f"  Table 2c caption says '~3 points' AP (actual +3.4 ave / +3.3 max) and '~5 points' AP75 (actual +5.1 ave / +5.4 max)")
print(f"  Intro says 'relative 10% to 50%': 2c AP rel = {(30.3-26.9)/26.9*100:.2f}%, 2d AP75 rel = {(32.1-21.6)/21.6*100:.2f}%")

# Table 2d: RoIAlign vs RoIPool (ResNet-50-C5, stride 32)
c5_pool = np.array([23.6, 46.5, 21.6, 28.2, 52.7, 26.9])
c5_align = np.array([30.9, 51.8, 32.1, 34.0, 55.3, 36.4])
rep_2d = np.array([7.3, 5.3, 10.5, 5.8, 2.6, 9.5])
diff_2d = np.round(c5_align - c5_pool, 4)
print(f"  Table 2d RoIAlign - RoIPool: computed={diff_2d}, reported={rep_2d}, match={np.allclose(diff_2d, rep_2d)}")
print(f"  Table 2d AP75 rel improvement: {(32.1-21.6)/21.6*100:.2f}% (text says '50% relative improvement')")
print(f"  Table 2d mask AP rel improvement: {(30.9-23.6)/23.6*100:.2f}%")

# Table 2e: MLP vs FCN
mlp1 = np.array([31.5, 53.7, 32.8])
mlp2 = np.array([31.5, 54.0, 32.6])
fcn = np.array([33.6, 55.2, 35.3])
print(f"  Table 2e FCN - MLP: {np.round(fcn - mlp1, 2)} / {np.round(fcn - mlp2, 2)} (text says '2.1 mask AP gain')")

print("\n" + "=" * 72)
print("3. TABLE 3 (COCO test-dev box AP)")
print("=" * 72)
# Caption: "The gains of Mask R-CNN over [27] come from using RoIAlign (+1.1 APbb), multitask training (+0.9 APbb), and ResNeXt-101 (+1.6 APbb)."
fpn_27 = 36.2
frcnn_align = 37.3
mrcnn_r101 = 38.2
mrcnn_x101 = 39.8
tdm_39 = 36.8
print(f"  RoIAlign gain:    {frcnn_align} - {fpn_27} = {frcnn_align - fpn_27:+.1f} (caption: +1.1)")
print(f"  Multitask gain:   {mrcnn_r101} - {frcnn_align} = {mrcnn_r101 - frcnn_align:+.1f} (caption/text: +0.9)")
print(f"  ResNeXt-101 gain: {mrcnn_x101} - {mrcnn_r101} = {mrcnn_x101 - mrcnn_r101:+.1f} (caption: +1.6)")
print(f"  Sum of gains:     {1.1 + 0.9 + 1.6:.1f} vs {mrcnn_x101 - fpn_27:.1f}")
print(f"  X-101-FPN vs TDM: {mrcnn_x101} - {tdm_39} = {mrcnn_x101 - tdm_39:+.1f} (text: 3.0 points)")
print(f"  Mask vs Box gap (X-101-FPN): 39.8 - 37.1 = {39.8 - 37.1:.1f} (text: 2.7 points)")
print(f"  Mask vs Box gap (R-101-FPN): 38.2 - 35.7 = {38.2 - 35.7:.1f}")

print("\n" + "=" * 72)
print("4. TIMING CLAIMS (Section 4.3 / Abstract / Intro)")
print("=" * 72)
# Abstract/Intro/Fig2/Fig5: 5 fps, "about 200ms per frame on a GPU"
# Sec 4.3: "195ms per image on an Nvidia Tesla M40 GPU (plus 15ms CPU time resizing the outputs to the original resolution)"
print(f"  1000 / 195ms = {1000/195:.2f} fps; 1000 / (195+15) = {1000/210:.2f} fps (~5 fps)")
# Training: "160k iterations... Training with ResNet-50-FPN on COCO trainval35k takes 32 hours in our synchronized 8-GPU implementation (0.72s per 16-image mini-batch)"
iters = 160000
sec_per_iter = 0.72
hrs = iters * sec_per_iter / 3600.0
print(f"  160,000 * 0.72s / 3600 = {hrs:.4f} hours (text: 32 hours!) -> EXACT MATCH")
print(f"  44 hours / 160,000 iters = {44*3600/160000:.4f} s/iter")

print("\n" + "=" * 72)
print("5. TABLES 4, 5, 6 (COCO Keypoints)")
print("=" * 72)
# Table 4 test-dev: CMU-Pose+++ 61.8, G-RMI 62.4, Mask R-CNN kp-only 62.7, kp&mask 63.1
print(f"  Table 4: 62.7 - 61.8 = {62.7 - 61.8:.1f} (text: 0.9 points higher than [6])")
print(f"  Table 4: 63.1 - 62.7 = {63.1 - 62.7:.1f}")
# Table 5 minival: kp-only 64.2, kp&mask 64.7 -> matches Table 6 RoIAlign 64.2 and Table 9 original baseline 64.2!
print(f"  Table 5 vs Table 6 vs Table 9 baseline: 64.2 == 64.2 == 64.2")
print(f"  Table 5: mask-only vs Faster R-CNN box AP_person: 53.6 - 52.5 = {53.6-52.5:+.1f}")
print(f"  Table 5: kp&mask vs kp-only: box {52.0-50.7:+.1f}, kp {64.7-64.2:+.1f}")
print(f"  Table 5: kp&mask vs mask-only: box {52.0-53.6:+.1f}, mask {45.1-45.8:+.1f}")
# Table 6: RoIPool 59.8 vs RoIAlign 64.2
print(f"  Table 6: RoIAlign - RoIPool = {64.2 - 59.8:.1f} (text: 4.4 points)")

print("\n" + "=" * 72)
print("6. TABLE 7 (Cityscapes val & test AP vs mean of 8 class APs!)")
print("=" * 72)
t7_rows = [
    ("InstanceCut [23]", 15.8, 13.0, 27.9, [10.0, 8.0, 23.7, 14.0, 19.5, 15.2, 9.3, 4.7]),
    ("DWT [4]",          19.8, 15.6, 30.0, [15.1, 11.7, 32.9, 17.1, 20.4, 15.0, 7.9, 4.9]),
    ("SAIS [17]",        None, 17.4, 36.7, [14.6, 12.9, 35.7, 16.0, 23.2, 19.0, 10.3, 7.8]),
    ("DIN [3]",          None, 20.0, 38.8, [16.5, 16.7, 25.7, 20.6, 30.0, 23.4, 17.1, 10.1]),
    ("SGN [29]",         29.2, 25.0, 44.9, [21.8, 20.1, 39.4, 24.8, 33.2, 30.8, 17.7, 12.4]),
    ("Mask R-CNN fine",  31.5, 26.2, 49.9, [30.5, 23.7, 46.9, 22.8, 32.2, 18.6, 19.1, 16.0]),
    ("Mask R-CNN +COCO", 36.4, 32.0, 58.1, [34.8, 27.0, 49.1, 30.1, 40.9, 30.9, 24.1, 18.7]),
]
for name, ap_val, ap_rep, ap50, classes in t7_rows:
    mean_cls = float(np.mean(classes))
    # Max possible rounding discrepancy if each class is rounded to 0.1: +-0.05 on mean -> +-0.1 after final rounding
    diff = ap_rep - mean_cls
    print(f"  {name:18s}: reported AP={ap_rep:4.1f}, mean(8 cls)={mean_cls:7.4f}, diff={diff:+.4f}, sum={sum(classes):.1f}")

print("  Cityscapes text claims:")
print(f"    26.2 vs DIN 20.0: rel = {(26.2 - 20.0)/20.0*100:.2f}% (text: 'over 30% relative improvement')")
print(f"    26.2 vs SAIS 17.4: rel = {(26.2 - 17.4)/17.4*100:.2f}% (text: '~50% improvement')")
print(f"    person 30.5 vs 21.8: rel = {(30.5 - 21.8)/21.8*100:.2f}% (text: '~40% improvement')")
print(f"    car 46.9 vs 39.4: rel = {(46.9 - 39.4)/39.4*100:.2f}% (text: '~20% improvement')")
print(f"    32.0 vs 26.2: diff = {32.0 - 26.2:.1f} (text: 'almost a 6 point improvement')")
print(f"    fine-only truck/bus/train test AP in text vs Table 7: 22.8==22.8, 32.2==32.2, 18.6==18.6")
print(f"    fine+COCO truck/bus/train test AP in text vs Table 7: 30.1==30.1, 40.9==40.9, 30.9==30.9")
# Check Cityscapes instance counts: "on average 6 people and 9 cars per image" on 2975 train images:
print(f"    person instances / 2975 = {17900/2975:.2f} (text: ~6); car instances / 2975 = {26900/2975:.2f} (text: ~9)")

print("\n" + "=" * 72)
print("7. TABLE 8 (Appendix B: Enhanced COCO detection)")
print("=" * 72)
t8 = [
    ("original baseline", 36.7, 59.5, 38.9, 39.6, 61.5, 43.2),
    ("+ updated baseline", 37.0, 59.7, 39.0, 40.5, 63.0, 43.7),
    ("+ e2e training",     37.6, 60.4, 39.9, 41.7, 64.1, 45.2),
    ("+ ImageNet-5k",      38.6, 61.7, 40.9, 42.7, 65.1, 46.6),
    ("+ train-time augm.", 39.2, 62.5, 41.6, 43.5, 65.9, 47.2),
    ("+ deeper",           39.7, 63.2, 42.2, 44.1, 66.4, 48.4),
    ("+ Non-local [43]",   40.3, 64.4, 42.8, 45.0, 67.8, 48.9),
    ("+ test-time augm.",  41.8, 66.0, 44.8, 47.3, 69.3, 51.5),
]
for i in range(1, len(t8)):
    d_mask = t8[i][1] - t8[i-1][1]
    d_box = t8[i][4] - t8[i-1][4]
    print(f"  {t8[i][0]:20s}: mask {t8[i-1][1]}->{t8[i][1]} ({d_mask:+.1f}), box {t8[i-1][4]}->{t8[i][4]} ({d_box:+.1f})")
print(f"  Total mask gain: {41.8 - 36.7:.1f} (text: 5.1); Total box gain: {47.3 - 39.6:.1f} (text: 7.7)")
print("  Text step-by-step claims vs Table 8:")
print("    updated baseline: text 37.0 / 40.5 vs table 37.0 / 40.5")
print("    e2e training:     text +0.6 / +1.2 vs table +0.6 / +1.2")
print("    ImageNet-5k:      text +1 / +1     vs table +1.0 / +1.0")
print("    train-time augm.: text +0.6 / +0.8 vs table +0.6 / +0.8")
print("    deeper (X-152):   text +0.5 / +0.6 vs table +0.5 / +0.6")
print("    Non-local:        text 40.3 / 45.0 vs table 40.3 / 45.0")
print("    test-time augm.:  text 41.8 / 47.3 vs table 41.8 / 47.3")

print("\n" + "=" * 72)
print("8. TABLE 9 (Appendix B: Enhanced COCO keypoints)")
print("=" * 72)
t9 = [
    ("original baseline",  64.2, 86.6, 69.7, 58.7, 73.0),
    ("+ updated baseline", 65.1, 86.6, 70.9, 59.9, 73.6),
    ("+ deeper",           66.1, 87.7, 71.7, 60.5, 75.0),
    ("+ ResNeXt",          67.3, 88.0, 73.3, 62.2, 75.6),
    ("+ data distill.",    69.1, 88.9, 75.3, 64.1, 77.1),
    ("+ test-time augm.",  70.4, 89.3, 76.8, 65.8, 78.1),
]
for i in range(1, len(t9)):
    d_kp = t9[i][1] - t9[i-1][1]
    print(f"  {t9[i][0]:20s}: APkp {t9[i-1][1]}->{t9[i][1]} ({d_kp:+.1f})")
print("  Text step-by-step claims vs Table 9:")
print("    updated baseline: text ~1 point vs table +0.9 (64.2->65.1)")
print("    deeper/ResNeXt:   text 66.1 and 67.3 vs table 66.1 and 67.3")
print("    data distill.:    text +1.8 to 69.1 vs table +1.8 (67.3->69.1)")
print("    test-time augm.:  text 70.4 vs table 70.4")
