# Appendix Table C2 (null-imposed confidence intervals for Table 4) and
# Appendix Table C4 column 4 (combined controls).
# Numbers hardcoded from the paper:
#  - Table 4 coefficients/standard errors, columns 1-7:
#    -0.596 (0.114), -0.489 (0.100), -0.267 (0.099), -0.314 (0.107),
#    -0.310 (0.134), -0.290 (0.129), -0.432 (0.205)
#  - Table C2 null-imposed 95% intervals, columns 1-7:
#    [-1.059,-0.396], [-0.832,-0.309], [-0.568,-0.028], [-0.637,-0.018],
#    [-0.705,-0.002], [-0.699,0.002], [-1.207,0.122]
#  - Footnote 47 in Section 6.2.4 states that imposing the null widens
#    the confidence interval by 30-50%.
#  - Appendix Table C4, column 4: -0.232 (0.122)
from scipy.stats import norm

coefs = [-0.596, -0.489, -0.267, -0.314, -0.310, -0.290, -0.432]
ses = [0.114, 0.100, 0.099, 0.107, 0.134, 0.129, 0.205]
null_ci = [(-1.059, -0.396), (-0.832, -0.309), (-0.568, -0.028),
           (-0.637, -0.018), (-0.705, -0.002), (-0.699, 0.002),
           (-1.207, 0.122)]

print("Null-imposed intervals (Table C2) vs normal intervals from Table 4 SEs:")
for i, (c, se, (lo, hi)) in enumerate(zip(coefs, ses, null_ci), start=1):
    width_null = hi - lo
    width_normal = 2 * 1.96 * se
    pct = (width_null / width_normal - 1) * 100
    includes_zero = lo <= 0 <= hi
    print(f"  Column {i}: null width {width_null:.3f}, normal width "
          f"{width_normal:.3f}, {pct:.1f}% wider, includes zero: {includes_zero}")

t_c4 = -0.232 / 0.122
p_c4 = 2 * (1 - norm.cdf(abs(t_c4)))
print(f"Appendix Table C4 column 4: -0.232 (0.122), t = {t_c4:.3f}, "
      f"normal p = {p_c4:.4f} (not significant at 5%)")
print("Preferred Table 4 column 3 null-imposed interval [-0.568, -0.028] "
      "excludes zero, so the main column-3 result survives; columns 6-7 do not.")
