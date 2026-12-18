# Standalone scale check for the capacity / prompt-length figures.
# Figure captions report the mean over 3 trials and give no spread.
# For scale only, use standard deviations reported for the same benchmark
# (5-task ImageNet-R main results): CODA-P A_N SD = 0.38, DualPrompt SD = 0.50.
# With n = 3, the 95% t-interval half-width for a mean is t(0.975, df=2) * SD/sqrt(3).
import math
from scipy import stats

n = 3
tcrit = stats.t.ppf(0.975, n - 1)
for label, sd in [("CODA-P (SD 0.38)", 0.38), ("DualPrompt (SD 0.50)", 0.50)]:
    se = sd / math.sqrt(n)
    half = tcrit * se
    print(f"{label}: n=3 gives SE={se:.2f} points and 95% t half-width={half:.2f} points")
print("Subtleties smaller than roughly 1 point in a 3-trial mean curve therefore cannot")
print("be distinguished from run-to-run variation at the scale reported elsewhere in the paper,")
print("and the figures report no spread of their own to check this directly.")
