import math

def summarize(errors):
    n = len(errors)
    mae = sum(abs(e) for e in errors) / n
    var = sum((abs(e) - mae) ** 2 for e in errors) / n
    rmse = math.sqrt(sum(e * e for e in errors) / n)
    bound = math.sqrt(n) * mae
    return n, mae, var, rmse, bound

# Errors hardcoded from Table 1, Case 5 in the paper: 0, 0, 0, 8.
base = [0, 0, 0, 8]
print("Table 1 Case 5 (n, MAE, Var(|e|), RMSE, sqrt(n)*MAE):", summarize(base))
print("Case 5 repeated 25 times, n=100:", summarize(base * 25))
print("Equal errors, n=4:", summarize([2, 2, 2, 2]))
print("Equal errors, n=100:", summarize([2] * 100))
print("Same MAE and Var(|e|), n=2:", summarize([0, 8]))
print("Same MAE and Var(|e|), n=4:", summarize([0, 0, 8, 8]))
n, mae, var, rmse, bound = summarize(base * 25)
print("Identity check RMSE == sqrt(MAE^2 + Var(|e|)):", rmse == math.sqrt(mae ** 2 + var))
print("RMSE unchanged when n rises from 4 to 100:", summarize(base)[3] == summarize(base * 25)[3])
