import math

# Illustrative check of Section 5 equations for L_LD and L_GD (arXiv:2008.07281)
# Paper defines L_MAE = (1/N) sum_n sum_m |e_{n,m}| / alpha_m
# and adds N * sum_m ln(alpha_m) to form L_LD.
# Paper defines L_MSE = (1/N) sum_n sum_m |e_{n,m}|^2 / alpha_m^2
# and adds N * sum_m ln(alpha_m) to form L_GD.
N, d, err, alpha = 100, 10, 1.0, 2.0

paper_L_LD = (1.0 / N) * (N * d * err / alpha) + N * d * math.log(alpha)
true_avg_L_LD = (1.0 / N) * (N * d * err / alpha) + d * math.log(2.0 * alpha)
true_sum_L_LD = (N * d * err / alpha) + N * d * math.log(2.0 * alpha)

paper_L_GD = (1.0 / N) * (N * d * err**2 / alpha**2) + N * d * math.log(alpha)
true_avg_L_GD = (0.5 / N) * (N * d * err**2 / alpha**2) + d * math.log(math.sqrt(2.0 * math.pi) * alpha)

# Stationary points w.r.t. alpha for fixed |e| = 1.0:
# d/d(alpha) [e/alpha + N ln(alpha)] = -e/alpha^2 + N/alpha = 0 => alpha* = e/N
alpha_star_paper_LD = err / N
# d/d(alpha) [e^2/alpha^2 + N ln(alpha)] = -2 e^2/alpha^3 + N/alpha = 0 => alpha* = sqrt(2/N) * e
alpha_star_paper_GD = math.sqrt(2.0 / N) * err

print(f"L_LD (N={N}, d={d}, |e|={err}, alpha={alpha}): paper={paper_L_LD:.4f}, true_avg_NLL={true_avg_L_LD:.4f}, true_sum_NLL={true_sum_L_LD:.4f}")
print(f"Laplace optimal scale: paper alpha*={alpha_star_paper_LD:.4f} vs true MLE={err:.4f} (ratio={err/alpha_star_paper_LD:.1f}x)")
print(f"L_GD (N={N}, d={d}, |e|={err}, alpha={alpha}): paper={paper_L_GD:.4f}, true_avg_NLL={true_avg_L_GD:.4f}")
print(f"Gaussian optimal std:  paper alpha*={alpha_star_paper_GD:.4f} vs true MLE={err:.4f} (ratio={err/alpha_star_paper_GD:.2f}x)")
