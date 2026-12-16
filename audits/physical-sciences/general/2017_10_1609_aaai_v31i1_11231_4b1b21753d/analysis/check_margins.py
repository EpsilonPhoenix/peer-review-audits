import math

# Hardcoded from the paper's Tables 2, 3 and 4 (single-model error rates, %).
# Each pair is (label, non-residual top-1, residual top-1, non-residual top-5, residual top-5).
# Table 2 is single-crop on the non-blacklisted subset (~48,300 images);
# Tables 3 and 4 use all 50,000 validation images.
pairs = [
    ("Table 2, 1-crop, ResNet-v1 vs Inception-v3", 21.2, 21.3, 5.6, 5.5),
    ("Table 2, 1-crop, ResNet-v2 vs Inception-v4", 20.0, 19.9, 5.0, 4.9),
    ("Table 3, 12-crop, ResNet-v1 vs Inception-v3", 19.8, 19.8, 4.6, 4.6),
    ("Table 3, 12-crop, ResNet-v2 vs Inception-v4", 18.7, 18.7, 4.2, 4.1),
    ("Table 4, 144-crop, ResNet-v1 vs Inception-v3", 18.9, 18.8, 4.3, 4.3),
    ("Table 4, 144-crop, ResNet-v2 vs Inception-v4", 17.7, 17.8, 3.8, 3.7),
]

top1_diffs = []
top5_diffs = []
for label, nr_t1, r_t1, nr_t5, r_t5 in pairs:
    d1 = round(r_t1 - nr_t1, 1)
    d5 = round(r_t5 - nr_t5, 1)
    top1_diffs.append(d1)
    top5_diffs.append(d5)
    s1 = f"{d1:+.1f}" if d1 != 0 else "0.0"
    s5 = f"{d5:+.1f}" if d5 != 0 else "0.0"
    print(f"{label}: top-1 residual-minus-nonresidual = {s1} pp, "
          f"top-5 = {s5} pp")

for name, diffs in [("top-1", top1_diffs), ("top-5", top5_diffs)]:
    wins = sum(d < 0 for d in diffs)    # negative = residual error lower (better)
    losses = sum(d > 0 for d in diffs)
    ties = sum(d == 0 for d in diffs)
    print(f"{name}: residual better in {wins} of 6, worse in {losses} of 6, tied in {ties} of 6")

print("All 12 reported differences are 0.0 or 0.1 pp in magnitude: "
      f"max |diff| top-1 = {max(abs(d) for d in top1_diffs):.1f} pp, "
      f"top-5 = {max(abs(d) for d in top5_diffs):.1f} pp")

# Rounding: each value is reported to the nearest 0.1 pp, so a reported
# difference of 0.1 pp is compatible with a true difference anywhere in
# (0.0, 0.2) pp, and 0.0 with (-0.1, 0.1) pp. The rounding width (0.2 pp
# for a difference) is twice the largest reported margin.
print("A reported 0.1 pp gap from values rounded to nearest 0.1 pp spans "
      "true gaps (0.0, 0.2) pp; rounding uncertainty alone is as wide as the gap.")

# Scale of sampling noise if the two error rates were independent
# (illustrative scale only; the paper gives no per-image predictions and
# no repeated runs, so a paired comparison cannot be computed).
for p, label in [(0.20, "top-1 near 20%"), (0.05, "top-5 near 5%")]:
    se_pp = math.sqrt(2 * p * (1 - p) / 50000) * 100
    print(f"Independent-proportions SE of a difference at n=50000, {label}: "
          f"{se_pp:.3f} pp (0.1 pp margin is {0.1 / se_pp:.2f} of this SE)")

# 0.1 pp on 50,000 images is 50 images.
print(f"0.1 pp of 50000 images = {0.001 * 50000:.0f} images")
