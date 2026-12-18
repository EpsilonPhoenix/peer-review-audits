# Standalone check of cross-dataset spread in C1.
# Hardcoded numbers from Zhu et al.:
#  - Main text: GLASS significant greening "over 50%", GLOBMAP 43%, GIMMS LAI3g 25%.
#    (50.0 is used as a LOWER bound for ">50%", so the ratio below is a lower bound.)
#  - Main text: global greening trend 0.068 +/- 0.045 m2 m-2 yr-1 from the three data sets.
#  - Figure 2 legend panel (c): error bars show the standard deviation of trends
#    derived from satellite data. The main-text sentence does not define "+/-";
#    this check therefore also states the SD interpretation explicitly.
import math

glass = 50.0      # lower bound for "over 50%"
globmap = 43.0
gimms = 25.0
mean_trend = 0.068
spread = 0.045    # treated as SD across the 3 satellite trends, per Figure 2 legend
n = 3
t_crit_df2_975 = 4.302652729749275  # t_{0.975, df=2}

ratio = glass / gimms
range_pp = glass - gimms
relative_spread = spread / mean_trend
se = spread / math.sqrt(n)
t_stat = mean_trend / se
# Two-sided p-value for t with df=2 has closed form: p = 1 - |t|/sqrt(t^2+2)
p_two_sided = 1.0 - abs(t_stat) / math.sqrt(t_stat * t_stat + 2.0)
lo = mean_trend - t_crit_df2_975 * se
hi = mean_trend + t_crit_df2_975 * se

print(f"greening GLASS lower bound / GIMMS ratio: {ratio:.3f}")
print(f"greening range (GLASS lower bound - GIMMS), percentage points: {range_pp:.1f}")
print(f"GLOBMAP significant greening percent: {globmap:.1f}")
print(f"spread / mean global trend: {relative_spread:.3f}")
print(f"SE across n=3 datasets if spread is SD: {se:.4f}")
print(f"t statistic for mean trend (df=2): {t_stat:.3f}")
print(f"two-sided p-value (df=2): {p_two_sided:.3f}")
print(f"95% CI for mean trend across 3 datasets: [{lo:.3f}, {hi:.3f}]")
print("CI includes zero:", lo < 0.0 < hi)
