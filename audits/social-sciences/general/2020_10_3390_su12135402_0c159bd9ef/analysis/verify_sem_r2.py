# Modified MTAM: Table 15 (ATU R2=0.671) vs Table 16 (single predictor EF->ATU: beta=0.774, VIF=1, f2=1.49)
beta = 0.774
r2_from_beta = beta ** 2
f2_from_beta = r2_from_beta / (1 - r2_from_beta)
r2_reported = 0.671
f2_from_r2 = r2_reported / (1 - r2_reported)
print(f"EF->ATU beta^2 = {r2_from_beta:.4f}, implied f^2 = {f2_from_beta:.3f} (Table 16 reports f^2=1.49)")
print(f"Table 15 reported ATU R^2 = {r2_reported:.3f}, implied f^2 = {f2_from_r2:.3f}")
print(f"Discrepancy in R^2 = {r2_reported - r2_from_beta:+.4f}")
# Compare with Table 12 & 14 single-predictor path ATU->ST:
print(f"Check Table 12/14 ATU->ST: 0.605^2 = {0.605**2:.4f}, f^2 = {0.605**2/(1-0.605**2):.3f} (rep R^2=0.366, f^2=0.577)")
assert abs(f2_from_beta - 1.49) < 0.01 and abs(r2_reported - r2_from_beta) > 0.07
print("CONFIRMED: Table 15 ATU R^2=0.671 contradicts Table 16 single-predictor beta=0.774, f^2=1.49 (R^2=0.599).")
