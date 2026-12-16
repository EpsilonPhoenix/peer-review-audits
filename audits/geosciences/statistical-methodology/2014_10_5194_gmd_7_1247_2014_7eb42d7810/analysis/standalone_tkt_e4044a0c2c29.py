# Table 1, row n=4 (p. 1248); RMSE >= MAE stated Sec. 1 (p. 1247).
import itertools

rmse = [0.92, 0.65, 1.48, 1.02, 0.79]  # Table 1, n=4, p. 1248
mae = [0.70, 0.57, 1.33, 1.16, 0.76]  # Table 1, n=4, p. 1248
r4, m4 = rmse[3], mae[3]
print(f"n=4 seed 4: RMSE={r4:.2f} MAE={m4:.2f}")
print(f"difference RMSE-MAE={r4 - m4:.2f}; ratio={r4 / m4:.4f} (< 1)")
gap = (m4 - 0.005) - (r4 + 0.005)  # worst-case 2-decimal rounding
print(f"min impossible gap after rounding: {gap:.3f}")
valid = sum(
    all(r >= m for r, m in zip(rmse, perm))
    for perm in itertools.permutations(mae)
)
print(f"valid pairings of the 5 values: {valid}/120")
print("Conclusion: RMSE < MAE is impossible for any pairing.")
