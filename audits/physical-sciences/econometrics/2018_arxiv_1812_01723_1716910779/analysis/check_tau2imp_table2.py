# Standalone check of Table 2 (repeated cross-section Monte Carlo, n=1000,
# 10,000 replications, lambda=0.5). All inputs hardcoded from Table 2.
# Improved tau2 (tau_{2,imp}^{dr,rc}): DGP1 bias 0.005, RMSE 0.216, AsyV 42.1,
# Cover 0.937, bound 44.4; DGP2 bias 0.000, RMSE 0.213, AsyV 41.3, Cover 0.940,
# bound 46.4. Generic tau2 DGP1: bias 0.004, RMSE 0.216, AsyV 44.4, Cover 0.944.
# Improved tau1 contrast: DGP1 bias 0.014, RMSE 3.041, AsyV 9220.1, Cover 0.951;
# DGP2 bias -0.009, RMSE 3.282, AsyV 10686.2, Cover 0.949.
import math


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def check(name, bias, rmse, asyv, cover, bound):
    emp_var_n = (rmse**2 - bias**2) * 1000
    se_plug = math.sqrt(asyv / 1000)
    sd_emp = math.sqrt(rmse**2 - bias**2)
    pred_cover = Phi((1.959964 * se_plug - bias) / sd_emp) - Phi(
        (-1.959964 * se_plug - bias) / sd_emp
    )
    mcse = math.sqrt(0.95 * 0.05 / 10000)
    z = (cover - 0.95) / mcse
    print(
        f"{name}: empVarN={emp_var_n:.3f} AsyV/empVarN={asyv / emp_var_n:.4f} "
        f"AsyV/bound={asyv / bound:.4f} cover={cover:.3f} z_vs_0.95={z:.2f} "
        f"predicted_cover={pred_cover:.4f}"
    )


check("DGP1 tau2imp", 0.005, 0.216, 42.1, 0.937, 44.4)
check("DGP2 tau2imp", 0.000, 0.213, 41.3, 0.940, 46.4)
check("DGP1 tau2", 0.004, 0.216, 44.4, 0.944, 44.4)
check("DGP1 tau1imp", 0.014, 3.041, 9220.1, 0.951, 44.4)
check("DGP2 tau1imp", -0.009, 3.282, 10686.2, 0.949, 46.4)
print(f"coverage MCSE (10000 reps) = {math.sqrt(0.95 * 0.05 / 10000):.6f}")
