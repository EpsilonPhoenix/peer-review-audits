import math
from scipy import stats

# Standalone recomputation. All numbers hardcoded from the paper:
# Table 3 (CORe50, domain-incremental) and the statement that main
# results are averaged over 3 runs with standard deviation reported.
# n1 = n2 = 3 throughout. No local files are read.

def welch(label, m1, s1, m2, s2, n1=3, n2=3):
    a = s1**2 / n1
    b = s2**2 / n2
    se = math.sqrt(a + b)
    diff = m1 - m2
    t_stat = diff / se
    df = (a + b) ** 2 / (a**2 / (n1 - 1) + b**2 / (n2 - 1))
    p_value = 2 * stats.t.sf(abs(t_stat), df)
    crit = stats.t.ppf(0.975, df)
    print(f"{label}: diff={diff:.2f} SE={se:.4f} t={t_stat:.3f} df={df:.2f} "
          f"p={p_value:.4f} 95%CI=[{diff-crit*se:.2f}, {diff+crit*se:.2f}]")

def pooled(label, m1, s1, m2, s2, n1=3, n2=3):
    diff = m1 - m2
    sp2 = ((n1-1)*s1**2 + (n2-1)*s2**2) / (n1+n2-2)
    se = math.sqrt(sp2 * (1/n1 + 1/n2))
    t_stat = diff / se
    df = n1 + n2 - 2
    p_value = 2 * stats.t.sf(abs(t_stat), df)
    crit = stats.t.ppf(0.975, df)
    print(f"{label} [pooled sensitivity]: diff={diff:.2f} SE={se:.4f} t={t_stat:.3f} "
          f"df={df} p={p_value:.4f} 95%CI=[{diff-crit*se:.2f}, {diff+crit*se:.2f}]")

print("Table 3, 50/class buffer: L2P-R 81.07 (SD 0.13) vs rivals")
welch("L2P-R vs ER 80.10 (SD 0.56)", 81.07, 0.13, 80.10, 0.56)
welch("L2P-R vs Co2L 79.75 (SD 0.84)", 81.07, 0.13, 79.75, 0.84)
pooled("L2P-R vs ER", 81.07, 0.13, 80.10, 0.56)
pooled("L2P-R vs Co2L", 81.07, 0.13, 79.75, 0.84)

print("Table 3, no buffer (contrast, should exclude zero):")
welch("L2P 78.33 (SD 0.06) vs LwF 75.45 (SD 0.40)", 78.33, 0.06, 75.45, 0.40)

print("Table 4, task-agnostic check (no missed major flaw there):")
welch("L2P no-buffer 88.34 (SD 0.14) vs DER++ buffer 85.24 (SD 0.71)", 88.34, 0.14, 85.24, 0.71)
welch("L2P-R 88.92 (SD 0.39) vs DER++ 85.24 (SD 0.71)", 88.92, 0.39, 85.24, 0.71)
