# Standalone mechanism check (ILLUSTRATIVE series, not satellite data):
# can a whole-period Mann-Kendall test distinguish a pure step jump from a
# gradual trend? Hardcoded paper facts used: study period 1982-2009 inclusive
# is n=28 annual values; Figure 2a labels AVHRR sensor-changing times.
# Reviewer-chosen illustrative series: flat at 0 for 14 years, then flat at 1
# for 14 years. There is zero trend within either half; only a step exists.
import math

n_years = 2009 - 1982 + 1
y = [0.0]*14 + [1.0]*14
assert len(y) == n_years

S = 0
slopes = []
for i in range(n_years):
    for j in range(i+1, n_years):
        d = y[j] - y[i]
        S += 1 if d > 0 else (-1 if d < 0 else 0)
        slopes.append(d/(j-i))
slopes.sort()
k = len(slopes)
sen_slope = (slopes[k//2 - 1] + slopes[k//2]) / 2.0  # median pairwise slope

# Tie-corrected variance of S (two tie groups of 14)
tie_term = sum(t*(t-1)*(2*t+5) for t in [14, 14])
var_S = (n_years*(n_years-1)*(2*n_years+5) - tie_term) / 18.0
z = (S - 1) / math.sqrt(var_S)  # continuity correction
p_two_sided = 2.0 * (1.0 - 0.5*(1.0 + math.erf(z/math.sqrt(2.0))))

print(f"n annual values (1982-2009 inclusive): {n_years}")
print(f"illustrative series: flat 0 for 14 years, then flat 1 for 14 years (pure step)")
print(f"Mann-Kendall S: {S}")
print(f"Sen slope (per year): {sen_slope:.4f}")
print(f"tie-corrected Z: {z:.3f}")
print(f"two-sided p-value (normal approximation): {p_two_sided:.3e}")
print("step-only series called significant at 5%:", p_two_sided < 0.05)
