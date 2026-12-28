# Standalone verification of KR-20 vs KR-21 assumptions & algebraic identity
# Section 3.3 of Izah et al. (2024), ES Energy Environ., 23, 1057
# Pure Python stdlib (no external dependencies).

X = [
    [1, 1, 1, 0],
    [1, 1, 0, 0],
    [1, 1, 1, 1],
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [1, 1, 1, 0],
]
n = len(X)
k = len(X[0])
p = [sum(row[j] for row in X) / n for j in range(k)]
p_bar = sum(p) / k
var_items = [sum((row[j] - p[j]) ** 2 for row in X) / n for j in range(k)]
totals = [sum(row) for row in X]
t_mean = sum(totals) / n
var_total = sum((t - t_mean) ** 2 for t in totals) / n

sum_pq = sum(pi * (1.0 - pi) for pi in p)
k_pbar_qbar = k * p_bar * (1.0 - p_bar)
var_p = sum((pi - p_bar) ** 2 for pi in p) / k

alpha = (k / (k - 1)) * (1.0 - sum(var_items) / var_total)
kr20 = (k / (k - 1)) * (1.0 - sum_pq / var_total)
kr21 = (k / (k - 1)) * (1.0 - k_pbar_qbar / var_total)
gap_exact = (k / (k - 1)) * (k * var_p / var_total)

print(f"Item difficulties p_i: {[round(x, 4) for x in p]} (unequal)")
print(f"sum p_i(1-p_i) = {sum_pq:.6f} <= k*p_bar*(1-p_bar) = {k_pbar_qbar:.6f}")
print(f"Cronbach's alpha = {alpha:.6f}")
print(f"KR-20            = {kr20:.6f} (equals alpha: {abs(kr20 - alpha) < 1e-12})")
print(f"KR-21            = {kr21:.6f} (strictly lower: {kr21 < kr20})")
print(f"KR-20 - KR-21    = {kr20 - kr21:.6f} (exact identity: {gap_exact:.6f})")
