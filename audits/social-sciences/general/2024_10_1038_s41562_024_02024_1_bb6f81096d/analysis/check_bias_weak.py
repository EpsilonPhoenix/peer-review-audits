# Standalone check of the weak-synergy publication-bias results in Methods section 4.3.
# Reported: Egger beta=1.95, p=0.0016; rank tau=0.19, p<0.0001. Figure 1 reports k=370 effect sizes.
# Kendall tau standard error under no ties: sqrt(2*(2k+5)/(9*k*(k-1))).
import math

k = 370
tau = 0.19
se_tau = math.sqrt(2 * (2 * k + 5) / (9 * k * (k - 1)))
z = tau / se_tau
p_rank = math.erfc(abs(z) / math.sqrt(2))
p_egger = 0.0016

print(f"k={k} tau={tau} se_tau={se_tau:.6f}")
print(f"z={z:.4f} p_rank_two_sided={p_rank:.3e}")
print(f"p_egger_reported={p_egger} both_below_0.05={p_rank < 0.05 and p_egger < 0.05}")
print(f"weak_synergy_g_reported=0.64 CI 0.53 to 0.74")
