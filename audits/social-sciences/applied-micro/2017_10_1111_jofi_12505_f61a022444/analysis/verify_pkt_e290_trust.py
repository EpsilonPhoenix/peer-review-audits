# Table IV Panel C: crisis-period CSR coefficients in high- vs low-trust
# regions, and the reported high-minus-low difference test.
# All numbers are copied directly from Table IV Panel C in the paper.
# One standard deviation of CSR = 0.381 (Table I / Section III.E text).

sd_csr = 0.381
raw_high, raw_low = 0.0275, 0.0154
abn_high, abn_low = 0.0171, 0.0130
raw_diff_reported, raw_diff_p = 0.0121, 0.06
abn_diff_reported, abn_diff_p = 0.0041, 0.64

raw_diff = raw_high - raw_low
abn_diff = abn_high - abn_low
print(f"Raw return: high {raw_high} - low {raw_low} = {raw_diff:.4f} (reported {raw_diff_reported}); p-value for difference = {raw_diff_p}")
print(f"  significant at 5%? {raw_diff_p < 0.05}; significant at 10% only? {0.05 <= raw_diff_p < 0.10}")
print(f"  economic size of difference: {raw_diff:.4f} x {sd_csr} = {raw_diff*sd_csr*100:.2f} percentage points per month per SD")
print(f"Abnormal return: high {abn_high} - low {abn_low} = {abn_diff:.4f} (reported {abn_diff_reported}); p-value for difference = {abn_diff_p}")
print(f"  significant at 5%? {abn_diff_p < 0.05}; significant at 10%? {abn_diff_p < 0.10}")
print(f"  economic size of difference: {abn_diff:.4f} x {sd_csr} = {abn_diff*sd_csr*100:.2f} percentage points per month per SD")
print("Conclusion: the abnormal-return high-minus-low difference is not statistically distinguishable from zero (p=0.64), so describing it as a 'substantial difference' overstates the evidence; the raw difference is only marginal (p=0.06).")
