# R-squared values printed in the comparison-to-earlier-measures table,
# columns 1 to 6.
r2 = [0.68741, 0.68212, 0.60737, 0.60198, 0.71213, 0.71126]
for i, v in enumerate(r2, start=1):
    print(f"Column {i}: R2={v:.5f} = {100*v:.3f}%")
lo = min(r2)
hi = max(r2)
lo_col = r2.index(lo) + 1
hi_col = r2.index(hi) + 1
print(f"Minimum R2 = {100*lo:.3f}% in column {lo_col}")
print(f"Maximum R2 = {100*hi:.3f}% in column {hi_col}")
print(f"Unexplained range = {100-100*hi:.2f}% to {100-100*lo:.2f}%")
print("Text claims: 60.7% (column 3) to 72.8% (column 5)")
print(f"Column 3 table value = {100*r2[2]:.3f}%; column 5 table value = {100*r2[4]:.3f}%")
