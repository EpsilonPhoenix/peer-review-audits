# Standalone check of Table 4 (10-task ImageNet-R ablations, 5 trials each)
# against the ablation narrative. Values are mean +/- SD transcribed from Table 4:
#   CODA-P:               A_N 75.45 +/- 0.56, F_N 1.64 +/- 0.10
#   Ablate Attention:     A_N 74.52 +/- 0.65, F_N 1.67 +/- 0.13
#   Ablate Freezing:      A_N 74.60 +/- 0.64, F_N 2.29 +/- 0.10
#   Ablate Orthogonality: A_N 70.66 +/- 0.60, F_N 1.74 +/- 0.25
import math
from scipy import stats

n = 5
full_a, full_a_sd = 75.45, 0.56
full_f, full_f_sd = 1.64, 0.10
ablations = {
    "Ablate Attention": (74.52, 0.65, 1.67, 0.13),
    "Ablate Freezing": (74.60, 0.64, 2.29, 0.10),
    "Ablate Orthogonality": (70.66, 0.60, 1.74, 0.25),
}

def welch(m1, s1, m2, s2):
    v1, v2 = s1**2 / n, s2**2 / n
    se = math.sqrt(v1 + v2)
    t = (m1 - m2) / se
    df = (v1 + v2) ** 2 / (v1**2 / (n - 1) + v2**2 / (n - 1))
    p = 2 * stats.t.sf(abs(t), df)
    return t, df, p

print("Accuracy drops relative to full CODA-P (percentage points):")
for name, (ma, sa, mf, sf) in ablations.items():
    t, df, p = welch(full_a, full_a_sd, ma, sa)
    print(f"  {name}: accuracy drop {full_a - ma:.2f}; unpaired Welch t={t:.2f}, df={df:.1f}, p={p:.3g}")
print("Forgetting changes relative to full CODA-P (ablated minus full; positive = more forgetting):")
for name, (ma, sa, mf, sf) in ablations.items():
    t, df, p = welch(mf, sf, full_f, full_f_sd)
    print(f"  {name}: forgetting change {mf - full_f:+.2f}; unpaired Welch t={t:.2f}, df={df:.1f}, p={p:.3g}")
print(f"Bonferroni threshold for 3 ablations x 2 metrics = 0.05/6 = {0.05/6:.4f}")
print("Note: per-trial paired differences are not reported, so an unpaired Welch calculation")
print("from the published means/SDs is the only test computable from the summaries alone.")
