import math

# Counterexample to the last equality in Eq. (11) of Theorem 1, and a vacuity check.
# Paper formulas used: Eq. (10) dH = 2*sup|Pr_p[eta=1]-Pr_q[eta=1]| (range 0..2);
# Eq. (11) ends "= 2 (1 + dk(p, q)) + C1"; Gaussian kernel in Sec. 3.2 is
# ku(xi,xj)=exp(-||xi-xj||^2/gammau). Take p=delta_0, q=delta_1, gamma=100.
gamma = 100.0
k01 = math.exp(-1.0 / gamma)          # k(0,1); k(0,0)=k(1,1)=1
dk_sq = 1.0 + 1.0 - 2.0 * k01         # MMD^2 for the two point masses
dk = math.sqrt(dk_sq)
rhs11_without_C1 = 2.0 * (1.0 + dk)   # Eq. (11), before the estimation term C1
# Binary eta in Eq. (10): eta(0)=1, eta(1)=-1 separates perfectly.
# Linear losses in Eq. (11): L[eta=1]=-eta=-1 on source, L[eta=-1]=eta=-1 on target.
inf_loss_sum = -1.0 + -1.0            # this eta attains the infimum [-2, 2] range minimum
binary_expr = 2.0 * (1.0 - inf_loss_sum)  # Eq. (11) middle expression for binary eta
print(f"dk={dk:.6f}")
print(f"Eq11 RHS without C1 = 2*(1+dk) = {rhs11_without_C1:.6f}")
print(f"Eq10 dH maximum = 2.000000")
print(f"binary-eta Eq11 middle expression = {binary_expr:.6f}")
print(f"difference (binary expr - RHS without C1) = {binary_expr-rhs11_without_C1:.6f}")
# If Eq. (11) held, combining with eps_t <= eps_s + dH + C0 forces
# eps_t <= eps_s + 2*dk + (2 + C0 + C1): the constant in Theorem 1 is at least 2.
# Risks are probabilities in [0,1], so the resulting bound always exceeds 1.
for dk_val in (0.0, dk, 0.5, 1.0):
    print(f"dk={dk_val:.6f} -> min theorem RHS with eps_s=0 and forced constant>=2: {2.0*dk_val+2.0:.6f} (>1, trivial)")
