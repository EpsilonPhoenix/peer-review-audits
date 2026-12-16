# Section 2, p. 1248: 'MAE is suitable to describe uniformly
# distributed errors' -- checked against Normal and Laplace errors.
import math

# Scale estimation: n * Var(estimator / true scale), asymptotic.
# Uniform(-a,a): MAE-based 1/3 (Sec. 2 model), RMSE-based 1/5.
u_mae, u_rmse = 1 / 3, 1 / 5
# Normal(0,sigma^2): MAE-based pi/2 - 1, RMSE-based 1/2.
n_mae, n_rmse = math.pi / 2 - 1, 1 / 2
# Laplace(0,b): MAE-based 1, RMSE-based 5/4 (MAE is the MLE).
l_mae, l_rmse = 1.0, 5 / 4
print(f"Uniform scale ARE(MAE vs RMSE)={u_rmse / u_mae:.4f} (3/5)")
print(f"Normal scale ARE(MAE vs RMSE)={n_rmse / n_mae:.4f} (1/(pi-2))")
print(f"Laplace scale ARE(MAE vs RMSE)={l_rmse / l_mae:.4f} (5/4)")
# Location: Uniform median var a^2/n vs mean a^2/(3n); Normal 2/pi.
print(f"Uniform location ARE(median vs mean)={1 / 3:.4f}")
print(f"Normal location ARE(median vs mean)={2 / math.pi:.4f}")
print("Uniform MLE for scale is max|e_i| (L-infinity), not MAE.")
print("RMSE beats MAE more on Uniform than on Normal;")
print("MAE beats RMSE only for heavy-tailed Laplace errors.")
