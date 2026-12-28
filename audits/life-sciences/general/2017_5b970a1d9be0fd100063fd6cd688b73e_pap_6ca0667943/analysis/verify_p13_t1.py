# Self-contained verification of Abstract "similar performance" claim vs Table 1
# Source: Gallagher et al. (2017), NeurIPS 2017, Table 1 & Abstract
import math
def z_test(m1, se1, m2, se2):
    z = (m1 - m2) / math.sqrt(se1**2 + se2**2)
    p = math.erfc(abs(z) / math.sqrt(2.0))
    return m1 - m2, z, p

pairs = [
    ("Genotype AUROC: Welch+PCA vs CSFA",   0.922, 0.013, 0.685, 0.067),
    ("Genotype AUROC: Welch+PCA vs dCSFA",  0.922, 0.013, 0.731, 0.064),
    ("Behavior %: Welch+PCA vs CSFA",       87.5,  1.5,   82.8,  0.9),
    ("Behavior %: Welch+PCA vs dCSFA",      87.5,  1.5,   83.1,  0.6),
    ("Genotype AUROC: dCSFA-3 vs W+PCA-3",  0.741, 0.099, 0.528, 0.045),
    ("Behavior %: dCSFA-3 vs W+PCA-3",      70.7,  1.9,   54.7,  0.4),
]
for label, m1, se1, m2, se2 in pairs:
    d, z, p = z_test(m1, se1, m2, se2)
    print(f"{label:38s}: diff={d:+6.3f}, z={z:+5.2f}, p={p:.5f}")
assert z_test(0.922, 0.013, 0.685, 0.067)[2] < 0.001
print("CONFIRMED: CSFA trails Welch+PCA by 0.237 AUROC (z=3.47, p=0.0005) on genotype classification.")
