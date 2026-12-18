# Sections 3.3-3.6 each report an overall median and two period medians
# (2020-2022 and up until 2019), which together partition the same studies by period.
# If the periods partition one set of values, the combined median must lie
# between the two period medians: at least half of each period's values lie at
# or below that period's median, so at least half of all values lie at or below
# the larger period median.
data = {
    "stress": (32.5, 10.7, 33.9),
    "burnout": (28.8, 27.6, 25.09),
    "anxiety": (26.0, 38.9, 26.0),
    "depression": (30.7, 23.5, 24.1),
}
for outcome, (overall, post_2020, pre_2020) in data.items():
    lo = min(post_2020, pre_2020)
    hi = max(post_2020, pre_2020)
    inside = lo <= overall <= hi
    print(f"{outcome}: overall median {overall}%, period medians {post_2020}% and {pre_2020}% -> allowed range [{lo}, {hi}], inside: {inside}")
# Empirical sanity check of the bound with a fixed seed:
import random
import statistics
random.seed(20220827)
violations = 0
for _ in range(20000):
    a = [random.uniform(0, 100) for _ in range(random.randint(1, 12))]
    b = [random.uniform(0, 100) for _ in range(random.randint(1, 12))]
    combined = statistics.median(a + b)
    lo = min(statistics.median(a), statistics.median(b))
    hi = max(statistics.median(a), statistics.median(b))
    if combined < lo - 1e-9 or combined > hi + 1e-9:
        violations += 1
print("randomised combined-median bound violations in 20000 trials:", violations)
