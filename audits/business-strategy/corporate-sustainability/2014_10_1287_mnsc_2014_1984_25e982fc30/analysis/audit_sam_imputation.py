import math
import numpy as np

# Compare univariate index differences under (a) complete-case (n_Low=37, n_High=74)
# vs (b) missing=0 imputation (n_Low=90, n_High=90) against reported multivariate coefficients!

# 1. Table 2 (Governance, 5 items: 4 SAM items + Sust comm)
# Low: [21.6, 14.7, 21.6, 8.1, 10.8] -> mean = 15.36%
# High: [52.7, 40.9, 35.1, 17.6, 32.4] -> mean = 35.74%
t2_low = [21.6, 14.7, 21.6, 8.1, 10.8]
t2_high = [52.7, 40.9, 35.1, 17.6, 32.4]
print(f"Table 2 (Governance):")
print(f"  Complete-case mean diff:  {(np.mean(t2_high) - np.mean(t2_low))/100:.4f}")
print(f"  Zero-imputed (37/90, 74/90) approx diff: {(np.mean(t2_high)*74/90 - np.mean(t2_low)*37/90)/100:.4f}")
print(f"  Table 2B OLS coef:        0.144 (p=0.006)")

# 2. Table 3 (Stakeholder Engagement, 11 items - ALL exact 37/74!)
t3_low = [2.7, 10.8, 0.0, 2.7, 2.7, 13.5, 8.1, 0.0, 5.4, 0.0, 0.0]
t3_high = [31.1, 45.9, 14.9, 32.4, 18.9, 36.5, 36.5, 16.2, 32.4, 31.1, 20.3]
print(f"\nTable 3 (Stakeholder Engagement):")
print(f"  Complete-case mean diff:  {(np.mean(t3_high) - np.mean(t3_low))/100:.4f}")
print(f"  Zero-imputed (37/90, 74/90) mean diff:   {(np.mean(t3_high)*74/90 - np.mean(t3_low)*37/90)/100:.4f}")
print(f"  Table 3B OLS coef:        0.245 (p<.0001)")

# 3. Table 5 (Employees, Customers, Suppliers, Assurance)
t5a_low = [16.2, 26.3, 26.3, 89.5]
t5a_high = [54.1, 77.4, 64.5, 95.2]
t5b_low = [2.7, 10.8, 2.7, 8.1, 8.1, 8.1, 2.7]
t5b_high = [5.4, 18.9, 8.1, 18.9, 16.2, 14.9, 6.8]
t5c_low = [18.2, 25.7, 0.0, 0.0, 0.0, 5.7, 25.7, 0.0, 8.1, 0.0, 8.1]
t5c_high = [50.0, 45.6, 12.3, 17.4, 6.6, 17.4, 62.9, 8.1, 18.6, 12.3, 14.9]
t5d_low = [1.4, 5.4, 5.4, 5.4, 5.4, 2.7, 2.7, 5.4, 2.7, 0.0, 8.1, 5.4, 5.4]
t5d_high = [11.1, 14.9, 14.9, 14.9, 12.2, 16.2, 5.4, 14.9, 12.2, 5.4, 12.2, 12.2, 13.5]

for name, lo, hi, ols in [
    ("Employees", t5a_low, t5a_high, 0.174),
    ("Customers", t5b_low, t5b_high, 0.013),
    ("Suppliers", t5c_low, t5c_high, 0.089),
    ("Assurance", t5d_low, t5d_high, 0.115),
]:
    print(f"\nTable 5 ({name}):")
    print(f"  Complete-case mean diff:  {(np.mean(hi) - np.mean(lo))/100:.4f}")
    print(f"  Zero-imputed approx diff: {(np.mean(hi)*74/90 - np.mean(lo)*37/90)/100:.4f}")
    print(f"  Table 5E OLS coef:        {ols:.3f}")

# 4. Table 6B cols 5 & 6 (Social & Env Integrated, Logistic Odds Ratios)
for name, kl, kh, rep_or, rep_p in [
    ("Social Integrated", 2, 19, 5.395, 0.031),
    ("Env Integrated", 4, 24, 4.143, 0.028),
]:
    or_cc = (kh / (74 - kh)) / (kl / (37 - kl))
    se_cc = math.sqrt(1/kh + 1/(74-kh) + 1/kl + 1/(37-kl))
    or_imp = (kh / (90 - kh)) / (kl / (90 - kl))
    se_imp = math.sqrt(1/kh + 1/(90-kh) + 1/kl + 1/(90-kl))
    print(f"\nTable 6B ({name}):")
    print(f"  Complete-case (37 vs 74): OR = {or_cc:.3f} (SE_logOR = {se_cc:.3f})")
    print(f"  Zero-imputed  (90 vs 90): OR = {or_imp:.3f} (SE_logOR = {se_imp:.3f})")
    print(f"  Reported Logistic OR:     OR = {rep_or:.3f} (p = {rep_p:.3f})")
