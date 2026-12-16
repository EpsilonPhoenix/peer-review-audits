# Audit of Section IX.D numbers (all hardcoded from the paper text).
# 1) Relative drops recomputed from the displayed percentages.
pairs = [
    ("word normalisation, word error", 7.3, 4.6, "37%"),
    ("word normalisation, character error", 3.5, 2.0, "43%"),
    ("SDNN/HMM, word error", 38.0, 26.0, "32%"),
    ("SDNN/HMM, character error", 12.4, 8.2, "34%"),
    ("HOS no dictionary, word error", 22.5, 17.0, "24.4%"),
    ("HOS no dictionary, character error", 8.5, 6.3, "25.6%"),
    ("HOS 25461-word dictionary, word error", 4.6, 3.2, "30.4%"),
    ("HOS 25461-word dictionary, character error", 2.0, 1.4, "30.0%"),
]
print("relative drops from displayed percentages:")
for name, before, after, reported in pairs:
    drop = 100 * (before - after) / before
    print(f"  {name}: {drop:.2f}% (reported {reported})")

# 2) Integer counts consistent with each reported rate (standard rounding).
def counts_rounding_to(pct, n, decimals):
    half = 0.5 * 10 ** (-decimals)
    return [k for k in range(n + 1) if pct - half <= 100 * k / n < pct + half]


rate_checks = [
    ("isolated uppercase", 2.99, 9122, 2),
    ("isolated lowercase", 4.15, 8201, 2),
    ("isolated digits", 1.4, 2938, 1),
    ("isolated punctuation", 4.3, 881, 1),
    ("word test, before word normalisation", 7.3, 881, 1),
    ("word test, after word normalisation / HOS dictionary baseline", 4.6, 881, 1),
    ("word test, SDNN/HMM before global training", 38.0, 881, 0),
    ("word test, SDNN/HMM after global training", 26.0, 881, 0),
    ("word test, HOS no dictionary before", 22.5, 881, 1),
    ("word test, HOS no dictionary after", 17.0, 881, 0),
    ("word test, HOS dictionary after global training", 3.2, 881, 1),
    ("word test, 350-word dictionary", 1.6, 881, 1),
]
print("integer-count feasibility (standard rounding):")
for name, pct, n, dec in rate_checks:
    ks = counts_rounding_to(pct, n, dec)
    print(f"  {name}: {pct}% on {n} -> {ks if len(ks) <= 3 else str(len(ks)) + ' counts'}")

# 3) Is the reported 25.6% character-error drop attainable from unrounded
# rates that display as 8.5% and 6.3%?
drops = []
for a100 in range(845, 855):
    for b100 in range(625, 635):
        a, b = a100 / 100, b100 / 100
        drops.append(100 * (a - b) / a)
print(f"HOS character drop attainable from rates displaying as 8.5/6.3: "
      f"{min(drops):.2f}% to {max(drops):.2f}% (reported 25.6%)")

# 4) Worst-case paired (McNemar) bounds from word-error marginals on 881 words:
# net = before_wrong - after_wrong; discordant pairs range from net (no new
# errors) to before_wrong + after_wrong (disjoint error sets).
import math


def mcnemar_z_range(before_wrong, after_wrong):
    net = before_wrong - after_wrong
    return net / math.sqrt(before_wrong + after_wrong), net / math.sqrt(net)


for name, before_wrong, after_wrong in [
    ("SDNN/HMM no dictionary (335 -> 229)", 335, 229),
    ("HOS no dictionary (198 -> 150)", 198, 150),
    ("HOS dictionary (40 -> 28)", 40, 28),
]:
    lo, hi = mcnemar_z_range(before_wrong, after_wrong)
    print(f"  {name}: McNemar z between {lo:.2f} and {hi:.2f} for any paired table with these marginals")
