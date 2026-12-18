"""Standalone audit checks for Goyal et al. (2017) ImageNet minibatch scope.

All numbers are hardcoded from the paper's Tables 1-2, the ablation
sub-tables (learning-rate scaling, BN gamma init, ResNet-101) in the
LaTeX source, and the minibatch-sweep figure legend values.
No local workspace files are read.
"""
import math
from scipy import stats


def welch(name_a, m_a, s_a, name_b, m_b, s_b, n=5):
    diff = m_b - m_a
    se = math.sqrt(s_a**2 / n + s_b**2 / n)
    t = diff / se
    df = ((s_a**2 / n + s_b**2 / n) ** 2) / (((s_a**2 / n) ** 2) / (n - 1) + ((s_b**2 / n) ** 2) / (n - 1))
    p = 2 * stats.t.sf(abs(t), df)
    lo = diff - stats.t.ppf(0.975, df) * se
    hi = diff + stats.t.ppf(0.975, df) * se
    print(f"{name_b} - {name_a}: diff={diff:+.2f}pp SE={se:.3f} t={t:.2f} df={df:.1f} p={p:.4f} 95% CI [{lo:+.2f},{hi:+.2f}]")
    return diff, se, t, df, p


print("== Learning-rate scaling arithmetic (eta = 0.1 * kn/256) ==")
for kn in (256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536):
    print(f"kn={kn}: eta={0.1 * kn / 256:.3f}  (kn/256={kn/256:g}x)")
print(f"sqrt scaling at 8k: 0.1*sqrt(32) = {0.1 * math.sqrt(32):.4f}")

print("\n== Table 1: warmup strategies at 8k (mean+-std, 5 trials) ==")
welch("256 baseline", 23.60, 0.12, "8k gradual", 23.74, 0.09)
welch("256 baseline", 23.60, 0.12, "8k no warmup", 24.84, 0.37)
welch("256 baseline", 23.60, 0.12, "8k constant", 25.88, 0.56)
welch("8k gradual", 23.74, 0.09, "8k no warmup", 24.84, 0.37)
welch("8k gradual", 23.74, 0.09, "8k constant", 25.88, 0.56)
welch("8k no warmup", 24.84, 0.37, "8k constant", 25.88, 0.56)
print(f"Text checks: no-warmup minus baseline = {24.84-23.60:.2f}pp (text: ~1.2); gradual minus baseline = {23.74-23.60:.2f}pp (text: within 0.14)")

print("\n== Table 2: learning-rate ablation ==")
welch("256 eta0.10", 23.60, 0.12, "256 eta0.05", 23.92, 0.10)
welch("256 eta0.10", 23.60, 0.12, "256 eta0.20", 23.68, 0.09)
welch("8k eta0.10x32", 23.74, 0.09, "8k eta0.05x32", 24.27, 0.08)
welch("8k eta0.10x32", 23.74, 0.09, "8k eta0.20x32", 24.05, 0.18)
welch("8k eta0.10x32", 23.74, 0.09, "8k sqrt scaling", 26.22, 0.03)
welch("8k eta0.10x32", 23.74, 0.09, "8k fixed eta0.1", 41.67, 0.10)
print("Caption slip check: LR sub-caption attaches 23.68% to eta=0.1 at kn=256,")
print("but table rows give eta=0.10 -> 23.60 and eta=0.20 -> 23.68; gap =", round(23.68 - 23.60, 2), "pp")

print("\n== BN gamma-init ablation (source sub-table; 5 trials) ==")
welch("256 gamma=1", 23.84, 0.18, "256 gamma=0", 23.60, 0.12)
welch("8k gamma=1", 24.11, 0.07, "8k gamma=0", 23.74, 0.09)
se_int = math.sqrt((0.18**2 + 0.12**2 + 0.07**2 + 0.09**2) / 5)
print(f"Improvement interaction (8k imp 0.37 minus 256 imp 0.24) = 0.13pp, SE={se_int:.3f}, t={0.13/se_int:.2f} (descriptive 'slightly larger')")

print("\n== ResNet-101 ablation (source sub-table; 5 trials) ==")
welch("R101 256", 22.08, 0.06, "R101 8k", 22.36, 0.09)
print("Text itself reports this 0.28pp increase and calls 8k the edge of the regime for ResNet-101.")

print("\n== Minibatch sweep, Figure 1 / training-curve legends (mean+-std) ==")
sweep = [(64, 23.48, None), (128, 23.49, 0.12), (256, 23.60, 0.12), (512, 23.48, 0.09),
         (1024, 23.53, 0.08), (2048, 23.49, 0.11), (4096, 23.56, 0.12), (8192, 23.74, 0.09),
         (16384, 24.79, 0.27), (32768, 27.55, 0.28), (65536, 33.96, 0.80)]
for kn, m, s in sweep:
    print(f"kn={kn}: {m:.2f}% " + (f"(+-{s})" if s else "(no std plotted)"))
vals_le8k = [m for kn, m, s in sweep if kn <= 8192]
print(f"Range up to 8k: {min(vals_le8k):.2f}-{max(vals_le8k):.2f} (span {max(vals_le8k)-min(vals_le8k):.2f}pp); 16k-256 = {24.79-23.60:.2f}pp")

print("\n== ImageNet-5k (figure values in source plotting script) ==")
in5k = {256: 25.83, 512: 25.80, 1024: 25.71, 2048: 25.71, 4096: 25.90, 8192: 26.09, 16384: 27.01}
print(in5k)
print(f"8k-256 = {26.09-25.83:.2f}pp (text: 0.26); elbow remains between 8k and 16k as on ImageNet-1k")

print("\n== Figure training-curve endpoint (no warmup, vector data extracted) ==")
print(f"Baseline final training error 21.57 vs 8k no-warmup 23.69: gap = {23.69-21.57:.2f}pp (text: ~2.1)")

print("\n== Granularity (GRIM-style sanity) ==")
print("Per-trial error = median of final 5 epochs on 50,000 val images (multiples of 0.002pp in 1 decimal-pp units i.e. 0.002%);")
print("mean of 5 such medians has granularity 0.0004pp, so 2-decimal reported means are always attainable: no GRIM failure possible.")
