# Standalone check of the Section V-A additive-model Shapley claim.
# Paper claim checked (Section V-A, Eq. (4) payoff v(S) = f(x_S), absent features set to 0):
# for an additive model f(x) = sum_i f_i(x_i), the Shapley values are phi_i = f_i(x_i).
# Counterexample hard-coded below: f_i(t) = a_i*t + b_i, so f_i(0) = b_i != 0.
# No local files are read; only the Python standard library is used.
import itertools
import math

n = 3
x = [2.0, -1.0, 3.0]          # input being explained
a = [1.0, 2.0, 4.0]           # f_i(t) = a_i*t + b_i
b = [5.0, 7.0, -2.0]          # b_i = f_i(0)

def v(S):
    # v(S) = f(x_S): features in S keep x_i, features outside S are set to 0.
    return sum(a[i] * x[i] + b[i] if i in S else b[i] for i in range(n))

def shapley(i):
    total = 0.0
    players = set(range(n))
    others = sorted(players - {i})
    for r in range(len(others) + 1):
        for S in itertools.combinations(others, r):
            S = set(S)
            alpha = math.factorial(len(S)) * math.factorial(n - 1 - len(S)) / math.factorial(n)
            total += alpha * (v(S | {i}) - v(S))
    return total

phi = [shapley(i) for i in range(n)]
fi_xi = [a[i] * x[i] + b[i] for i in range(n)]
fi_xi_minus_fi_0 = [a[i] * x[i] for i in range(n)]  # f_i(x_i) - f_i(0)
f_x = sum(fi_xi)
f_zero = sum(b)

print("phi =", phi)
print("f_i(x_i) =", fi_xi)
print("f_i(x_i) - f_i(0) =", fi_xi_minus_fi_0)
print("sum phi_i =", sum(phi))
print("f(x) =", f_x)
print("f(0,0,0) =", f_zero)
print("f(x) - f(0,0,0) =", f_x - f_zero)
print("phi_i equals f_i(x_i)-f_i(0), not f_i(x_i); sum phi_i = f(x)-f(0), not f(x)")
