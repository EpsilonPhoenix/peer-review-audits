import numpy as np

# Deterministic exact-model example for Section 6, eqs. (6.4)-(6.5).
# One treated cohort g=4, T=6, plus never-treated. y is generated exactly from
# the (6.4) span: NT trend slope pi_t = 0.3*t on x, moderating effect at s=5 is 0.8.
T, g = 6, 4
treated = []
for i in range(80):
    treated.append(1 if i < 40 else 0)  # first 40: cohort 4; rest: never-treated
treated = np.array(treated, dtype=float)
x = np.array([((i * 37) % 11 - 5) / 3.0 for i in range(80)])
xbar_g = x[treated == 1].mean()
xdot = x - xbar_g
gamma = {t: 0.4 * t for t in range(1, T + 1)}
pi = {t: 0.3 * t for t in range(1, T + 1)}          # NT trend coefficients on x
theta = {1: 0.9, 2: -0.4}                            # pre-trend effects (s<g-1)
lam = {1: 0.2, 2: -0.1}                              # pre-trend x-slopes
tau = {4: 1.1, 5: 1.2, 6: 1.3}                       # ATTs
delta = {4: 0.5, 5: 0.8, 6: 0.6}                     # moderating effects

y = np.zeros((80, T))
for i in range(80):
    d = treated[i]
    for t in range(1, T + 1):
        v = 1.0 + 2.0 * d + pi[1] * x[i] + 0.3 * d * xdot[i]  # intercept, cohort, x, dg.xdot
        v += gamma[t] + (pi[t] - pi[1]) * x[i]                # time effects + f_t.xi (t>=2)
        if d == 1 and t < g - 1:
            v += theta[t] + lam[t] * xdot[i]
        if d == 1 and t >= g:
            v += tau[t] + delta[t] * xdot[i]
        y[i, t - 1] = v

def ols(X, yy):
    b, *_ = np.linalg.lstsq(X, yy, rcond=None)
    return b

# Regression (6.4): leads (s=1,2), lags (s=4,5,6), interactions with xdot,
# controls 1, dg, x, dg.xdot, f_2..f_6, f_t.x (t>=2). Reference period s=3.
cells = [1, 2, 4, 5, 6]
rows = []
for i in range(80):
    d = treated[i]
    for t in range(1, T + 1):
        r = [1.0 if (d == 1 and t == s) else 0.0 for s in cells]
        for s in cells:
            r.append(((1.0 if (d == 1 and t == s) else 0.0) * xdot[i]))
        r += [1.0, d, x[i], d * xdot[i]]
        r += [1.0 if t == s else 0.0 for s in range(2, T + 1)]
        r += [(1.0 if t == s else 0.0) * x[i] for s in range(2, T + 1)]
        rows.append(r)
b64 = ols(np.array(rows), y.reshape(-1))
delta_64_s5 = b64[cells.index(5) + len(cells)]  # coef on dg.f_5t.xdot_ig in (6.4)

# Long-difference regression (6.5) for g=4, s=5: y_5 - y_3 on 1, dg, xdot, dg.xdot.
dy = y[:, 4] - y[:, 2]
X65 = np.column_stack([np.ones(80), treated, xdot, treated * xdot])
b65 = ols(X65, dy)
main_xdot = b65[2]       # coefficient on xdot_ig (main effect) in (6.5)
inter_xdot = b65[3]      # coefficient on dg.xdot_ig (interaction) in (6.5)

print(f"(6.4) moderating effect delta_4,5 = {delta_64_s5:.4f}")
print(f"(6.5) main xdot coefficient = {main_xdot:.4f}")
print(f"(6.5) dg.xdot interaction coefficient = {inter_xdot:.4f}")
print(f"main minus (6.4) moderating = {main_xdot - delta_64_s5:.4f}")
print(f"interaction minus (6.4) moderating = {inter_xdot - delta_64_s5:.4f}")
