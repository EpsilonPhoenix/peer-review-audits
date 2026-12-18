import math

# Hardcoded from Table 3 (Section 7.2) of the paper.
# Section 7.2 states the MTFL split is 10k training / 3k test images.
n_test = 3000

comparisons = [
    ("40x40 gender: GradNorm vs Equal Weights", 17.3, 20.3),
    ("40x40 smiles: GradNorm vs Kendall et al.", 16.9, 18.5),
    ("40x40 smiles: GradNorm vs Equal Weights", 16.9, 19.2),
    ("160x160 gender: GradNorm vs Equal Weights", 14.4, 18.6),
    ("160x160 smiles: GradNorm vs Equal Weights", 15.4, 17.4),
]

print(f"n_test={n_test} (Section 7.2: 10k train / 3k test)")
for label, gradnorm_pct, other_pct in comparisons:
    p_g = gradnorm_pct / 100.0
    p_o = other_pct / 100.0
    diff_pp = other_pct - gradnorm_pct
    # Independent two-proportion approximation (paired predictions are not reported).
    se_ind = math.sqrt(p_g * (1 - p_g) / n_test + p_o * (1 - p_o) / n_test)
    z_ind = (p_o - p_g) / se_ind
    p_ind = math.erfc(abs(z_ind) / math.sqrt(2.0))
    # Worst-case paired (McNemar) bound from marginals alone:
    # discordant fraction is at most p_g + p_o, giving the smallest possible z.
    d_max = p_g + p_o
    z_worst = (p_o - p_g) * math.sqrt(n_test / d_max)
    p_worst = math.erfc(abs(z_worst) / math.sqrt(2.0))
    print(
        f"{label}: GradNorm={gradnorm_pct:.1f}% other={other_pct:.1f}% "
        f"diff={diff_pp:.1f}pp z_ind={z_ind:.2f} p_ind={p_ind:.4f} "
        f"z_worst_paired={z_worst:.2f} p_worst_paired={p_worst:.4f}"
    )
