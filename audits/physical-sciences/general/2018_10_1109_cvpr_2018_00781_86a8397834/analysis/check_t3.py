import math
# Illustrative mean absolute errors A (no accessing local files).
# Paper Eq. (7) form plugged with an L1 loss: f(sigma) = A/(2*sigma^2) + log(sigma)
# Proper Laplace negative log-likelihood per scalar observation, averaged:
# g(b) = A/b + log(2*b), where b is the Laplace scale.
# Both optima below are found by ternary-style numeric search on log-scale.

def minimise_on_log_scale(func):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        m1 = lo + (hi - lo) / 3.0
        m2 = hi - (hi - lo) / 3.0
        if func(math.exp(m1)) < func(math.exp(m2)):
            hi = m2
        else:
            lo = m1
    x = math.exp((lo + hi) / 2.0)
    return x, func(x)

for A in [0.5, 2.0, 5.0]:
    f = lambda s, A=A: A / (2.0 * s * s) + math.log(s)
    g = lambda b, A=A: A / b + math.log(2.0 * b)
    s_opt, f_opt = minimise_on_log_scale(f)
    b_opt, g_opt = minimise_on_log_scale(g)
    w_paper = 1.0 / (2.0 * s_opt * s_opt)
    w_laplace = 1.0 / b_opt
    print(f"A={A}: paper-form sigma={s_opt:.6f} (sigma^2={s_opt*s_opt:.6f}), effective weight={w_paper:.6f}")
    print(f"A={A}: Laplace scale b={b_opt:.6f}, effective weight={w_laplace:.6f}, ratio Laplace/paper={w_laplace/w_paper:.6f}")
