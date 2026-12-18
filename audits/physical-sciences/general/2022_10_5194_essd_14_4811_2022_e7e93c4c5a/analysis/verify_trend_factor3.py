import math

# Numbers hardcoded from the paper:
# Executive summary rounded trends since 2010: data products +0.7, models +0.2 GtC/yr per decade, "factor of 3".
exec_data = 0.7
exec_model = 0.2
# Results Section 3.5.2, since 2010: GOBMs 0.21 +/- 0.14, data products 0.66 +/- 0.38, central SOCEAN 0.44 GtC/yr per decade.
gobm = 0.21
gobm_se = 0.14
data = 0.66
data_se = 0.38
central_reported = 0.44
# Results Section 3.5.2, since 2002 for comparison: GOBMs 0.28 +/- 0.07, data products 0.61 +/- 0.17.
gobm02 = 0.28
gobm02_se = 0.07
data02 = 0.61
data02_se = 0.17

def compare(label, g, g_se, d, d_se):
    diff = d - g
    se_diff = math.sqrt(g_se**2 + d_se**2)
    z = diff / se_diff
    p_two_sided = math.erfc(abs(z) / math.sqrt(2))
    ratio = d / g
    g_lo, g_hi = g - 1.96 * g_se, g + 1.96 * g_se
    d_lo, d_hi = d - 1.96 * d_se, d + 1.96 * d_se
    central = (g + d) / 2
    central_se = 0.5 * se_diff
    print(label)
    print(f"  ratio_data_over_model = {ratio:.3f}")
    print(f"  difference = {diff:.2f} GtC/yr per decade")
    print(f"  SE of difference = sqrt({g_se}^2 + {d_se}^2) = {se_diff:.3f}")
    print(f"  z = difference / SE = {z:.2f}")
    print(f"  two-sided normal p = {p_two_sided:.3f}")
    print(f"  model 95% interval = [{g_lo:.2f}, {g_hi:.2f}]")
    print(f"  data-product 95% interval = [{d_lo:.2f}, {d_hi:.2f}]")
    print(f"  average of the two trends = {central:.3f} (propagated SE {central_se:.3f})")
    return central

print(f"Executive-summary rounded ratio = {exec_data} / {exec_model} = {exec_data/exec_model:.2f}")
c2010 = compare("Since 2010 (Results Section 3.5.2):", gobm, gobm_se, data, data_se)
print(f"  reported central trend = {central_reported}, computed average = {c2010:.3f}")
compare("Since 2002 (Results Section 3.5.2, for comparison):", gobm02, gobm02_se, data02, data02_se)
print("Conclusion: since 2010 the 0.45 difference is 1.11 SE, p about 0.27, and the 95% intervals overlap and both include zero.")
