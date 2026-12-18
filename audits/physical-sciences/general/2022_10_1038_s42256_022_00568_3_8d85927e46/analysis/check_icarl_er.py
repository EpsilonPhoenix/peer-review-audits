# Standalone check: iCaRL vs ER, class-incremental.
# Table 3 Split CIFAR-100 (10 seeds): iCaRL 37.83 +- 0.21, ER 37.57 +- 0.21.
# Contrast Table 2 Split MNIST (20 seeds): iCaRL 92.49 +- 0.12, ER 88.79 +- 0.20.
# Paper reports no paired per-seed differences, so SE(diff) uses independent SEMs:
# sqrt(sem1^2 + sem2^2). No file reads.
import math

def compare(label, a, sea, b, seb):
    diff = a - b
    se = math.sqrt(sea**2 + seb**2)
    z = diff / se
    p = math.erfc(abs(z) / math.sqrt(2))
    print(
        f"{label}: {a:.2f} - {b:.2f} = {diff:.2f} pp; "
        f"SE(diff)={se:.3f}; z={z:.2f}; two-sided normal p={p:.3g}; "
        f"relative to ER = {100*diff/b:.2f}%"
    )

compare("Split CIFAR-100 Class-IL iCaRL vs ER", 37.83, 0.21, 37.57, 0.21)
compare("Split MNIST Class-IL iCaRL vs ER (contrast)", 92.49, 0.12, 88.79, 0.20)
