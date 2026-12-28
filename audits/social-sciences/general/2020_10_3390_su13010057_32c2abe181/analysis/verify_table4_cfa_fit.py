# Verify Table 4 CFA fit index consistency (N = 184)
# Source: Khan et al. (2021), Sustainability 13(1), 57, Section 4.4, Table 4
import math

def chi2_sf(x, df):
    """Upper-tail chi-square p-value Q(df/2, x/2) using stdlib math only."""
    a, z = df / 2.0, x / 2.0
    if z < a + 1.0:
        term = s = 1.0 / a
        for n in range(1, 200):
            term *= z / (a + n)
            s += term
            if abs(term) < 1e-14 * abs(s):
                break
        return max(0.0, 1.0 - s * math.exp(-z + a * math.log(z) - math.lgamma(a)))
    b, c, d, h = z + 1.0 - a, 1e30, 1.0 / (z + 1.0 - a), 1.0 / (z + 1.0 - a)
    for i in range(1, 200):
        an = -i * (i - a)
        b += 2.0
        d = 1.0 / (an * d + b if abs(an * d + b) > 1e-30 else 1e-30)
        c = b + an / c if abs(b + an / c) > 1e-30 else 1e-30
        delta = c * d
        h *= delta
        if abs(delta - 1.0) < 1e-14:
            break
    return math.exp(-z + a * math.log(z) - math.lgamma(a)) * h

N, cmin_df, rep_rmsea, rep_p_tbl, rep_p_txt = 184, 2.041, 0.020, 0.134, 0.135
rmsea_nm1 = math.sqrt((cmin_df - 1.0) / (N - 1.0))
rmsea_n = math.sqrt((cmin_df - 1.0) / N)
print(f"Reported CMIN/DF={cmin_df}, N={N}")
print(f"Implied RMSEA (N-1 denom) = {rmsea_nm1:.4f} (vs reported {rep_rmsea:.3f}, ratio={rmsea_nm1/rep_rmsea:.2f}x)")
print(f"Implied RMSEA (N denom)   = {rmsea_n:.4f}")
assert rmsea_nm1 > 0.07 and rmsea_nm1 > 3.5 * rep_rmsea
print(f"Reported chi2 p-value: table={rep_p_tbl}, text={rep_p_txt}")
for df in [1, 2, 10, 50, 70]:
    print(f"  df={df:2d}: chi2={cmin_df*df:6.2f}, p={chi2_sf(cmin_df*df, df):.6g}")
assert chi2_sf(cmin_df * 2, 2) < rep_p_tbl and chi2_sf(cmin_df * 70, 70) < 1e-6
print("CONFIRMED: CMIN/DF=2.041 at N=184 is mathematically incompatible with RMSEA=0.020 and p=0.134/0.135.")
