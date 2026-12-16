# NEW R3 check answering the meta-review scope objection on its own terms:
# use ONLY Table 2 (single-crop, non-blacklisted subset), hardcoded below.
# No local files are read; every number is embedded in this script.

pairs = [
    # (label, non-residual %, residual %)
    ("Table2 ResNet-v1 vs Inception-v3 top-1", 21.2, 21.3),
    ("Table2 ResNet-v1 vs Inception-v3 top-5", 5.6, 5.5),
    ("Table2 ResNet-v2 vs Inception-v4 top-1", 20.0, 19.9),
    ("Table2 ResNet-v2 vs Inception-v4 top-5", 5.0, 4.9),
]

diffs = []
for label, nonres, res in pairs:
    d = round(res - nonres, 1)
    diffs.append(d)
    print(label + ": residual-minus-nonresidual = " + format(d, "+.1f") + " pp")

top1 = [diffs[0], diffs[2]]
top5 = [diffs[1], diffs[3]]
print("Scoped single-crop top-1 outcomes (negative=residual better): worse, better =", top1)
print("Scoped single-crop top-5 outcomes (negative=residual better):", top5)
assert top1 == [0.1, -0.1], "top-1 is sign-split even in the scoped setting"
assert all(abs(d) == 0.1 for d in diffs), "every scoped gap equals one reporting step"
print("All four scoped gaps have magnitude exactly 0.1 pp (one reporting step).")

# Caption inventory for the same scoped comparisons (hardcoded from captions).
captions = [
    ("Figure 21 top-1 ResNet-v1", "slightly worse"),
    ("Figure 22 top-5 ResNet-v1", "slightly better"),
    ("Figure 23 top-1 ResNet-v2", "slightly better"),
    ("Figure 24 top-5 ResNet-v2", "slightly better"),
]
for name, wording in captions:
    print(name + " caption wording: " + wording)

# Rounding-interval enumeration: values rounded to nearest 0.1 pp.
for nonres, res in [(21.2, 21.3), (20.0, 19.9)]:
    lo = (res - 0.05) - (nonres + 0.05)
    hi = (res + 0.05) - (nonres - 0.05)
    print("reported " + str(nonres) + "% vs " + str(res) +
          "%: true residual-minus-nonresidual in approx. (" + format(lo, ".2f") +
          ", " + format(hi, ".2f") + ") pp, width " + format(hi - lo, ".2f") + " pp")
    assert abs((hi - lo) - 0.2) < 1e-9

# One-image illustration on the approx. non-blacklisted subset:
# paper states about 1700 images were omitted from 50000.
n = 50000 - 1700
c1, c2 = 10263, 10264
p1 = c1 / n * 100
p2 = c2 / n * 100
print("counts " + str(c1) + "/" + str(n) + " = " + format(p1, ".4f") +
      "% rounds to " + str(round(p1, 1)) + "%; counts " + str(c2) + "/" + str(n) +
      " = " + format(p2, ".4f") + "% rounds to " + str(round(p2, 1)) +
      "%; difference = 1 image = " + format(p2 - p1, ".4f") + " pp")
assert round(p1, 1) == 21.2 and round(p2, 1) == 21.3
print("0.1 pp on approx. " + str(n) + " images = " + format(0.001 * n, ".1f") + " images")
print("CONCLUSION: even granting the single-crop scope restriction, top-1 is sign-split")
print("and every reported margin is a single rounding step whose true size can approach zero.")
