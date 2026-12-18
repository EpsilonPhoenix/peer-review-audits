# Standalone check of manager-request magnitudes in Section 6.2 and Table 4, column 3.
# Hardcoded from the paper: coefficient -0.00875, DV mean 0.0377 (Table 4);
# text baseline "approximately 6 percentage points" and "almost 25% decline" (Section 6.2).
coef = -0.00875          # Table 4, Share Req. Manager
dv_mean = 0.0377         # Table 4, DV Mean
stated_baseline = 0.06   # Section 6.2 text: approximately 6 percentage points

print(f"coefficient = {coef:.5f} ({coef*100:.3f} percentage points)")
print(f"as % of stated 6pp baseline = {coef/stated_baseline*100:.2f}%")
print(f"as % of Table 4 DV mean 0.0377 = {coef/dv_mean*100:.2f}%")
print(f"baseline implied by a 25% decline = {abs(coef)/0.25:.4f} ({abs(coef)/0.25*100:.2f}%)")
print(f"coefficient needed for 25% of 6pp = {-0.25*stated_baseline:.5f}")
print(f"needed / table coefficient = {(0.25*stated_baseline)/abs(coef):.3f}x")
