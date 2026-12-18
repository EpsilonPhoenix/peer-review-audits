# Standalone check of Table 3 buffer-1000 gap (no file reads).
# Values hardcoded from Table 3 (mean +- reported spread):
# buffer 1000: ER 75.18+-1.50, DER 75.97+-2.08, DER++ 76.03+-1.61
# buffer 500:  ER 65.04+-1.53, DER 69.11+-1.66, DER++ 69.62+-1.59
# buffer 200:  ER 49.27+-2.25, DER 55.22+-1.67, DER++ 54.16+-3.02
# Welch two-sample test treating +- as SD across n runs (n=10 per Section 4.2;
# sensitivity for n=3 also printed). Table 3 itself does not state n.
import math
from scipy import stats

def welch(m1, s1, m2, s2, n):
    diff = m1 - m2
    se = math.sqrt(s1 * s1 / n + s2 * s2 / n)
    t = diff / se
    df = (s1 * s1 / n + s2 * s2 / n) ** 2 / (
        (s1 * s1 / n) ** 2 / (n - 1) + (s2 * s2 / n) ** 2 / (n - 1)
    )
    p = 2 * stats.t.sf(abs(t), df)
    return diff, se, t, df, p

er1000, der1000, derpp1000 = (75.18, 1.50), (75.97, 2.08), (76.03, 1.61)
print(f"ER interval (mean+-spread): [{er1000[0]-er1000[1]:.2f}, {er1000[0]+er1000[1]:.2f}]")
print(f"DER interval: [{der1000[0]-der1000[1]:.2f}, {der1000[0]+der1000[1]:.2f}]")
print(f"DER++ interval: [{derpp1000[0]-derpp1000[1]:.2f}, {derpp1000[0]+derpp1000[1]:.2f}]")
for n in (10, 3):
    for name, (m, s) in (("DER", der1000), ("DER++", derpp1000)):
        diff, se, t, df, p = welch(m, s, er1000[0], er1000[1], n)
        print(f"n={n} {name} vs ER at buffer 1000: diff={diff:.2f} SE={se:.3f} t={t:.2f} df={df:.1f} p={p:.3f}")
for buf, er, der, derpp in (
    (200, (49.27, 2.25), (55.22, 1.67), (54.16, 3.02)),
    (500, (65.04, 1.53), (69.11, 1.66), (69.62, 1.59)),
):
    for name, (m, s) in (("DER", der), ("DER++", derpp)):
        diff, se, t, df, p = welch(m, s, er[0], er[1], 10)
        print(f"n=10 {name} vs ER at buffer {buf}: diff={diff:.2f} SE={se:.3f} t={t:.2f} df={df:.1f} p={p:.4f}")
