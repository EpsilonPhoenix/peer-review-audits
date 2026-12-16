import math
# Section 6.2: each official split has 600 test pairs. Section 6.3: authors merge two splits (1200 test pairs per fold) and use 5 folds instead of the official 10 folds.
# Binomial sampling SD of a fold accuracy at p=0.80 (near Table 3 accuracies 0.78-0.81):
p = 0.80
sd600 = math.sqrt(p * (1 - p) / 600)
sd1200 = math.sqrt(p * (1 - p) / 1200)
print(f"p={p:.2f} sd_600={sd600:.4f} sd_1200={sd1200:.4f} ratio={sd1200 / sd600:.3f}")
print(f"folds: official=10 merged={5} test_pairs_per_fold: official=600 merged={2 * 600}")
