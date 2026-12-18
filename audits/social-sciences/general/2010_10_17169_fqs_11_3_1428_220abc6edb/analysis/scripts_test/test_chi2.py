import math
observed = [114, 54, 52, 39, 60, 64, 53, 53, 37, 34]
total = sum(observed)
expected = total / 10
chi2 = sum((o - expected) ** 2 / expected for o in observed)
reported = 108.475
def chi2_sf(x, df=9):
    a = df / 2
    z = x / 2
    q = math.erfc(math.sqrt(z))
    cur = 0.5
    while cur < a - 1e-12:
        q = q + math.exp(cur * math.log(z) - z - math.lgamma(cur + 1))
        cur += 1.0
    return q
p_value = chi2_sf(chi2)
print(f"total={total} expected_per_digit={expected}")
print(f"recomputed_chi2={chi2:.4f} reported_chi2={reported} difference={reported-chi2:.4f}")
print(f"df=9 p_value={p_value:.3e}")
print(f"critical_value_df9_alpha0.001=27.877 recomputed_exceeds_critical={chi2 > 27.877}")
