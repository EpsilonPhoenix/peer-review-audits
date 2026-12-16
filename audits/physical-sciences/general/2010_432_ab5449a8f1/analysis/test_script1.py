import math
# One nonzero per-component mean example: mu=[1,1]. Paper preprocessing subtracts a mean before the extractor (Sections 5.1/6.2): z=(x-mu)/s; take s=1 (a positive scale cannot remove the shift).
W = [[1.0, -0.5], [-0.5, 1.0], [0.5, 0.5]]
mu = [1.0, 1.0]
def feat(x, subtract=True):
    z = [x[i] - (mu[i] if subtract else 0.0) for i in range(2)]
    return [max(0.0, sum(W[j][i] * z[i] for i in range(2))) for j in range(3)]
def cos(a, b):
    na = math.sqrt(sum(v * v for v in a)); nb = math.sqrt(sum(v * v for v in b))
    return sum(a[i] * b[i] for i in range(3)) / (na * nb)
A = [0.0, 2.0]; B = [3.0, 2.0]; alpha = 2.0
Asc = [alpha * v for v in A]; Bsc = [alpha * v for v in B]
for subtract in [False, True]:
    c0 = cos(feat(A, subtract), feat(B, subtract))
    c1 = cos(feat(Asc, subtract), feat(Bsc, subtract))
    print(f"subtract_mean={subtract}: cosine={c0:.4f} scaled_cosine={c1:.4f} change={abs(c1 - c0):.4f}")
