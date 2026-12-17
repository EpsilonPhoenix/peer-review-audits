# Standalone check of the Figure S1 / Table S1 asymptote wording.
# Accuracies hardcoded exactly as printed in Table S1 (top end of the curve).
import math

data = {
    250: 0.38428,
    500: 0.47568,
    750: 0.51470,
    1000: 0.54094,
    1300: 0.55176,
}
print(f"caption_rise_1000_to_1300 = {data[1300]-data[1000]:.6f}")
print("lo hi gain slope_per_example gain_per_doubling")
pairs = [(250, 500), (500, 750), (750, 1000), (1000, 1300)]
for lo, hi in pairs:
    gain = data[hi] - data[lo]
    slope = gain / (hi - lo)
    per_doubling = gain / math.log2(hi / lo)
    print(f"{lo} {hi} {gain:.5f} {slope:.8f} {per_doubling:.5f}")
last_gain = data[1300] - data[1000]
last_slope = last_gain / 300
last_per_doubling = last_gain / math.log2(1300 / 1000)
print(f"last_segment_gain_percentage_points = {last_gain*100:.3f}")
print(f"last_segment_per_doubling_percentage_points = {last_per_doubling*100:.3f}")
print(f"linear_extrapolation_gain_1300_to_2600 = {last_slope*1300:.5f}")
print(f"runs_reported_per_dataset_size = 1 (one Table S1 value per size, no replicates or error bars reported)")
