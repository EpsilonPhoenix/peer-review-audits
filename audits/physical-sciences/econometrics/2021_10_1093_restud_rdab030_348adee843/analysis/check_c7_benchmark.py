# Standalone check of Table C7 benchmark rejection rates.
# Numbers hardcoded from the paper's Table C7:
# row (a) Normal shocks: SSIV exposure-robust 7.6%, SSIV null-imposed 5.2%,
#         conventional robust 6.8%, conventional null-imposed 5.0%.
# row (b) Wild bootstrap (benchmark): SSIV 8.0%, SSIV null-imposed 4.9%,
#         conventional robust 14.2%, conventional null-imposed 4.0%.
# row (d) 1/HHI=20: SSIV 7.3%, SSIV null-imposed 5.5%.
# rows (h)/(i): SSIV at L=100 is 9.7%, at L=25 is 10.4% (descriptive only below).
# Appendix A.11 states 10,000 simulations for the benchmark rows (a) and (b).
import math

n = 10000
p0 = 0.05
se = math.sqrt(p0 * (1 - p0) / n)
print(f"simulations n={n}, nominal rate={p0:.1%}")
print(f"Monte Carlo SE under the nominal rate = {se*100:.3f} percentage points")
rates = {
    "row (a) SSIV exposure-robust": 0.076,
    "row (a) SSIV null-imposed": 0.052,
    "row (a) conventional robust": 0.068,
    "row (a) conventional null-imposed": 0.050,
    "row (b) SSIV exposure-robust": 0.080,
    "row (b) SSIV null-imposed": 0.049,
    "row (b) conventional robust": 0.142,
    "row (b) conventional null-imposed": 0.040,
}
for label, p in rates.items():
    z = (p - p0) / se
    excess = (p - p0) * 100
    rel = (p / p0 - 1) * 100
    print(f"{label}: {p*100:.1f}%, excess {excess:+.1f} pp ({rel:+.0f}% relative), z={z:+.2f}")
print("row (d) SSIV exposure-robust descriptive: 7.3% vs 5.0% nominal = +2.3 pp (+46% relative)")
print("row (h) SSIV descriptive: 9.7% vs 5.0% nominal = +4.7 pp (+94% relative)")
print("row (i) SSIV descriptive: 10.4% vs 5.0% nominal = +5.4 pp (+108% relative)")
print("Conclusion: the non-null-imposed benchmark rates are many Monte Carlo SEs above 5%; the null-imposed SSIV rates are near 5%.")
