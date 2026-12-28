# Verify Appendix B Table A1 (3 units x 4 periods treatment matrix)
D = [
    [0, 0, 0, 0],
    [0, 0, 0, 1],
    [0, 1, 1, 1],
]
N, T = len(D), len(D[0])
total_cells = N * T
n_treated = sum(sum(row) for row in D)
n_untreated = total_cells - n_treated
row_means = [sum(row) / T for row in D]
col_means = [sum(D[i][t] for i in range(N)) / N for t in range(T)]
grand_mean = n_treated / total_cells

print(f"Grid: {N}x{T} = {total_cells} total cells")
print(f"Treated: {n_treated}, Untreated: {n_untreated} (paper states 12 untreated)")
print(f"Row means: {row_means}")
print(f"Col means: {[round(c, 4) for c in col_means]}")
print(f"True grand mean: {grand_mean:.6f} (1/3) vs Table A1 printed 5/6 = {5/6:.6f}")

treated_cells = [(1, 3), (2, 1), (2, 2), (2, 3)]
eps = {(i + 1, t + 1): D[i][t] - row_means[i] - col_means[t] + grand_mean for i, t in treated_cells}
eps_sum = sum(eps.values())
weights = {k: round(v / eps_sum, 4) for k, v in eps.items()}
print(f"TWFE weights using true grand mean 1/3: {weights}")
print("Reported TWFE weights: {(2, 4): 0.5, (3, 2): 0.3, (3, 3): 0.3, (3, 4): -0.1}")

assert abs(grand_mean - 5 / 6) > 0.49
assert n_untreated == 8 and n_untreated != 12
assert weights == {(2, 4): 0.5, (3, 2): 0.3, (3, 3): 0.3, (3, 4): -0.1}
print("VERIFIED: Grand mean printed as 5/6 (true 1/3) and untreated count stated as 12 (true 8); TWFE weights match 1/3.")
