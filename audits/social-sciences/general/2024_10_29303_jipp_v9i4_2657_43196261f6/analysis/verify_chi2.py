import math
from scipy.stats import chi2

# Values printed in the paper for both Equation (1) Krejcie & Morgan and
# Equation (2) Isaac & Michael: 1% = 6.634; 5% = 3.841; 10% = 2.076.
paper_values = {0.01: 6.634, 0.05: 3.841, 0.10: 2.076}
for alpha, paper_value in paper_values.items():
    correct = chi2.ppf(1 - alpha, 1)
    implied_alpha = chi2.sf(paper_value, 1)
    print(f"alpha={alpha:.2f} paper={paper_value:.3f} correct_df1={correct:.6f} implied_alpha={implied_alpha:.6f}")


def krejcie_morgan(N, chi2_value, P=0.5, d=0.05):
    return chi2_value * N * P * (1 - P) / ((N - 1) * d * d + chi2_value * P * (1 - P))


# Illustrative large population only, to quantify the effect of the wrong constant.
N, P, d = 10000, 0.5, 0.05
n_paper = krejcie_morgan(N, 2.076, P, d)
n_correct = krejcie_morgan(N, 2.705543454095404, P, d)
print(f"N={N} P={P} d={d}")
print(f"n_using_paper_2.076={n_paper:.4f} round_up={math.ceil(n_paper)}")
print(f"n_using_correct_2.705543={n_correct:.4f} round_up={math.ceil(n_correct)}")
print(f"shortfall_percent={(1 - n_paper / n_correct) * 100:.2f}")
print(f"large_N_ratio_paper_to_correct={2.076 / 2.705543454095404:.6f}")
