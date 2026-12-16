import math
# Tables 3 and 4: R2, MSE and RMSE values hardcoded from the paper.
# On one test set RMSE = sqrt(MSE) and R2 = 1 - MSE/MST, so the three rankings are the same
# squared-error ranking (MSE ascending, RMSE ascending, R2 descending) when MST is common.
hep = {"RF": (0.756, 0.133, 0.361), "LR": (0.535, 0.260, 0.498), "DT": (0.423, 0.311, 0.546)}
ob = {"RF": (0.865, 0.512, 0.714), "DT": (0.426, 2.170, 1.471), "LR": (0.254, 2.828, 1.681)}
def rankings(d):
    by_r2 = sorted(d, key=lambda k: -d[k][0])
    by_mse = sorted(d, key=lambda k: d[k][1])
    by_rmse = sorted(d, key=lambda k: d[k][2])
    return by_r2, by_mse, by_rmse
for label, d in [("Hepatitis Table 3", hep), ("Obesity Table 4", ob)]:
    by_r2, by_mse, by_rmse = rankings(d)
    print(f"{label}: R2 ranking={'>'.join(by_r2)} MSE ranking={'>'.join(by_mse)} RMSE ranking={'>'.join(by_rmse)} all_equal={by_r2 == by_mse == by_rmse}")
    for name, (r2, mse, rmse) in d.items():
        print(f"{label} {name}: implied variance MSE/(1-R2)={mse/(1-r2):.4f} sqrt(MSE)={math.sqrt(mse):.4f} reported RMSE={rmse:.3f}")
