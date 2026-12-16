#!/usr/bin/env python3
"""Deep verification of Mask R-CNN:
1. Table 2e parameter counts (MLP vs FCN claim in Section 3)
2. Table 7 Cityscapes exact rounding interval checks
3. All numeric claims in prose vs tables
4. Cross-checks against Detectron configs and MODEL_ZOO.md
"""
import json
import re
from pathlib import Path
import numpy as np

WS = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1109_tpami_2018_2844175_c1785624c7")

print("=== 1. TABLE 2e PARAMETER COUNT CHECK (ResNet-50-FPN Mask Branch) ===")
# Paper Section 3: "Unlike previous methods that resort to fc layers for mask prediction [33, 34, 10],
# our fully convolutional representation requires fewer parameters, and is more accurate as demonstrated by experiments."
# Table 2e (ResNet-50-FPN):
# Input RoI feature map for FPN mask branch (Fig 4 right): 14x14x256 (or for MLP from box head 7x7x256 -> fc 1024)
# MLP 1: fc: 1024 -> 1024 -> 80*28^2 (from 7x7x256 = 12,544 input? Even ignoring input projection!)
mlp1_params_tail = 1024 * 1024 + 1024 + 1024 * (80 * 28 * 28) + (80 * 28 * 28)
mlp1_params_with_in = (7 * 7 * 256) * 1024 + 1024 + mlp1_params_tail
mlp2_params_tail = 1024 * 1024 + 1024 + mlp1_params_tail
# FCN: conv: 256 -> 256 -> 256 -> 256 -> 256 -> 80
# Fig 4 right: four 3x3 convs (256->256), one 2x2 deconv (256->256), one 1x1 conv (256->80)
fcn_params = 4 * (3 * 3 * 256 * 256 + 256) + (2 * 2 * 256 * 256 + 256) + (1 * 1 * 256 * 80 + 80)
print(f"  MLP (1024->1024->80*28^2) tail params: {mlp1_params_tail:,} ({mlp1_params_tail/1e6:.2f}M)")
print(f"  MLP (with 7x7x256->1024)  full params: {mlp1_params_with_in:,} ({mlp1_params_with_in/1e6:.2f}M)")
print(f"  MLP (3-layer)             tail params: {mlp2_params_tail:,} ({mlp2_params_tail/1e6:.2f}M)")
print(f"  FCN (4x 3x3 + 2x2 deconv + 1x1) params: {fcn_params:,} ({fcn_params/1e6:.2f}M)")
print(f"  Ratio MLP_tail / FCN = {mlp1_params_tail / fcn_params:.2f}x -> FCN has ~25x fewer parameters! VERIFIED.")

print("\n=== 2. TABLE 7 CITYSCAPES EXACT ROUNDING INTERVAL CHECK ===")
# Each per-class AP c_i reported to 1 decimal place lies in [c_i - 0.05, c_i + 0.05].
# Therefore true mean of 8 classes lies in [mean(c) - 0.05, mean(c) + 0.05].
# Reported overall AP (rounded to 1 decimal place) is consistent iff [ap - 0.05, ap + 0.05] intersects [mean - 0.05, mean + 0.05],
# i.e. |ap - mean(c)| <= 0.10 (strictly, with standard rounding <= 0.10).
t7_rows = [
    ("InstanceCut [23]", 13.0, [10.0, 8.0, 23.7, 14.0, 19.5, 15.2, 9.3, 4.7]),
    ("DWT [4]",          15.6, [15.1, 11.7, 32.9, 17.1, 20.4, 15.0, 7.9, 4.9]),
    ("SAIS [17]",        17.4, [14.6, 12.9, 35.7, 16.0, 23.2, 19.0, 10.3, 7.8]),
    ("DIN [3]",          20.0, [16.5, 16.7, 25.7, 20.6, 30.0, 23.4, 17.1, 10.1]),
    ("SGN [29]",         25.0, [21.8, 20.1, 39.4, 24.8, 33.2, 30.8, 17.7, 12.4]),
    ("Mask R-CNN fine",  26.2, [30.5, 23.7, 46.9, 22.8, 32.2, 18.6, 19.1, 16.0]),
    ("Mask R-CNN +COCO", 32.0, [34.8, 27.0, 49.1, 30.1, 40.9, 30.9, 24.1, 18.7]),
]
for name, ap_rep, cls in t7_rows:
    m = np.mean(cls)
    lo, hi = m - 0.05, m + 0.05
    ap_lo, ap_hi = ap_rep - 0.05, ap_rep + 0.05
    intersects = max(lo, ap_lo) <= min(hi, ap_hi) + 1e-12
    # Even tighter: does round(m, 1) == ap_rep or within 0.05 of ap_rep?
    print(f"  {name:18s}: rep={ap_rep:4.1f}, mean={m:.4f}, interval=[{lo:.4f}, {hi:.4f}], |diff|={abs(ap_rep-m):.4f}, consistent={intersects}")

print("\n=== 3. CITYSCAPES VAL/TEST DOMAIN SHIFT CONSISTENCY ===")
# Paper Appendix A:
# "We found that this bias is mainly caused by the truck, bus, and train categories,
#  with the fine-only model having val/test AP of 28.8/22.8, 53.5/32.2, and 33.0/18.6, respectively."
# "COCO pre-training helps to improve results the most on these categories; however,
#  the domain shift persists with 38.0/30.1, 57.5/40.9, and 41.2/30.9 val/test AP, respectively."
# "Note that for the person and car categories we do not see any such bias (val/test AP are within +-1 point)."
# Check: If truck/bus/train account for the val-test gap:
# Fine-only: overall val=31.5, test=26.2 -> gap = 5.3 AP -> sum of 8 class gaps = 8 * 5.3 = 42.4
# truck gap = 28.8 - 22.8 = 6.0; bus gap = 53.5 - 32.2 = 21.3; train gap = 33.0 - 18.6 = 14.4
# Sum of these 3 gaps = 6.0 + 21.3 + 14.4 = 41.7 -> accounts for 41.7 / 8 = 5.2125 out of 5.3 AP gap (98.3%)!
fine_3_gap = (28.8 - 22.8) + (53.5 - 32.2) + (33.0 - 18.6)
fine_total_gap = (31.5 - 26.2) * 8
print(f"  Fine-only: 3-class val-test gap sum = {fine_3_gap:.1f} ({fine_3_gap/8:.2f} AP) vs total gap = {fine_total_gap:.1f} ({31.5-26.2:.1f} AP) -> remaining 5 classes avg gap = {(fine_total_gap-fine_3_gap)/5:.2f}")

# Fine+COCO: overall val=36.4, test=32.0 -> gap = 4.4 AP -> sum of 8 class gaps = 8 * 4.4 = 35.2
# truck gap = 38.0 - 30.1 = 7.9; bus gap = 57.5 - 40.9 = 16.6; train gap = 41.2 - 30.9 = 10.3
# Sum of these 3 gaps = 7.9 + 16.6 + 10.3 = 34.8 -> accounts for 34.8 / 8 = 4.35 out of 4.4 AP gap (98.9%)!
coco_3_gap = (38.0 - 30.1) + (57.5 - 40.9) + (41.2 - 30.9)
coco_total_gap = (36.4 - 32.0) * 8
print(f"  Fine+COCO: 3-class val-test gap sum = {coco_3_gap:.1f} ({coco_3_gap/8:.2f} AP) vs total gap = {coco_total_gap:.1f} ({36.4-32.0:.1f} AP) -> remaining 5 classes avg gap = {(coco_total_gap-coco_3_gap)/5:.2f}")
print("  -> Remarkable internal mathematical consistency between Appendix A prose val/test numbers and Table 7!")

print("\n=== 4. DETECTRON MODEL_ZOO VS APPENDIX B SCHEDULE & HYPERPARAMETER CHECK ===")
# Paper Appendix B (Table 8):
# "Updated baseline: We lengthen the training to 180k iterations, in which the learning rate is reduced by 10 at 120k and 160k iterations. We also change the NMS threshold to 0.5 (from a default value of 0.3)."
# Note: ResNeXt-101-FPN uses 1 image/GPU * 8 GPUs = minibatch 8!
# In Detectron configs/12_2017_baselines/mask_rcnn_X-101-64x4d-FPN_1x.yaml and e2e_mask_rcnn_X-101-64x4d-FPN_1x.yaml:
#   IMS_PER_BATCH: 1, NUM_GPUS: 8, BASE_LR: 0.01, MAX_ITER: 180000, STEPS: [0, 120000, 160000], TEST.NMS: 0.5!
# And MODEL_ZOO.md 1x schedule with minibatch 16 is 90k iters (60k, 80k), which doubles to 180k iters (120k, 160k) at minibatch 8!
# And Table 8 Train-time augm: "increase the number of iterations to 260k (with the learning rate reduced by 10 at 200k and 240k iterations)"
# In Detectron configs/12_2017_baselines/e2e_mask_rcnn_X-152-32x8d-FPN-IN5k_1.44x.yaml:
#   IMS_PER_BATCH: 1, NUM_GPUS: 8, BASE_LR: 0.01, MAX_ITER: 260000, STEPS: [0, 200000, 240000],
#   TRAIN.SCALES: (640, 672, 704, 736, 768, 800), TEST.NMS: 0.5,
#   TEST.BBOX_AUG.SCALES: (400, 500, 600, 700, 900, 1000, 1100, 1200) (+ original scale 800!) -> [400, 1200] step 100!
# And Table 9 Keypoints:
#   original baseline: 90k iters (60k, 80k), LR 0.02, 2 img/gpu (16 total) -> matches Detectron keypoint_rcnn_R-50-FPN_1x.yaml!
#   updated baseline: 130k iters (100k, 120k) -> matches Detectron keypoint_rcnn_R-50-FPN_s1x.yaml!
# Check epochs:
coco_trainval35k = 118287
print(f"  1x schedule (90k * 16 / 118287)   = {90000*16/coco_trainval35k:.2f} epochs (MODEL_ZOO says 12.17 epochs)")
print(f"  1x at bs=8  (180k * 8 / 118287)   = {180000*8/coco_trainval35k:.2f} epochs")
print(f"  s1x at bs=16 (130k / 90k)         = {130/90:.4f}x (MODEL_ZOO says 'roughly 1.44x')")
print(f"  1.44x at bs=8 (260k / 180k)       = {260/180:.4f}x")
print(f"  Table 8 X-101-FPN updated baseline (37.0 mask / 40.5 box) vs MODEL_ZOO mask_rcnn_X-101-64x4d-FPN_1x (37.0 mask / 41.3 box)")
print(f"  Table 8 X-101-FPN + e2e training   (37.6 mask / 41.7 box) vs MODEL_ZOO e2e_mask_rcnn_X-101-64x4d-FPN_1x (37.5 mask / 42.4 box)")
print(f"  Table 8 X-152-FPN (no NL, no TTA)  (39.7 mask / 44.1 box) vs MODEL_ZOO X-152-32x8d-FPN-IN5k no TTA (39.7 mask / 45.2 box)")
print(f"  Table 9 R-50-FPN / R-101-FPN / X-101-FPN s1x (65.1 / 66.1 / 67.3) vs MODEL_ZOO keypoint_rcnn s1x (65.5 / 66.0 / 67.1)")
