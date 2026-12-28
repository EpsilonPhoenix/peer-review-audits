# Standalone stdlib verification of Table 3 (ELSA-Brasil) C-statistic differences, CIs, and p-values
# Numbers embedded verbatim from Table 3, p. 28 (Dhingra et al., Eur Heart J / medRxiv)
import math

def norm_cdf(z):
    return 0.5 * math.erfc(-z / math.sqrt(2.0))

pcp_hf = 0.821
rows = [
    ("AI-ECG Model Output Probability", 0.810, 0.010, -0.149, 0.130, 0.89),
    ("AI-ECG Model Output Probability + Age + Sex", 0.881, 0.060, 0.039, 0.159, 0.23),
]
for name, c_val, rep_diff, lo, hi, rep_p in rows:
    true_diff = c_val - pcp_hf
    mid = 0.5 * (lo + hi)
    se = (hi - lo) / (2.0 * 1.959964)
    z = rep_diff / se
    p_calc = 2.0 * (1.0 - norm_cdf(abs(z)))
    print(f"{name}: c-PCP={true_diff:+.3f}, reported_diff={rep_diff:+.3f}, CI=({lo:.3f}, {hi:.3f}), mid={mid:+.4f}, implied_p={p_calc:.4f} (reported p={rep_p})")

se_fix = (0.159 - (-0.039)) / (2.0 * 1.959964)
z_fix = 0.060 / se_fix
p_fix = 2.0 * (1.0 - norm_cdf(abs(z_fix)))
print(f"If lower CI is -0.039: mid={0.5*(-0.039+0.159):+.4f}, SE={se_fix:.4f}, z={z_fix:.3f}, p={p_fix:.4f} (matches reported 0.23)")
