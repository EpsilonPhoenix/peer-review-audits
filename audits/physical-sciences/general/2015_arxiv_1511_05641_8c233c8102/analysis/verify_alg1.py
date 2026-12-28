# Standalone stdlib check of Net2WiderNet Algorithm 1 vs text equation
x = [1.2, 0.7]
W1 = [[0.5, -0.3], [0.8, 0.6]]   # 2x2: input(2) -> hidden1(2)
W2 = [[0.4, 0.9], [-0.2, 0.7]]   # 2x2: hidden1(2) -> output(2)

def relu_mv(W, v):
    m, n = len(W), len(W[0])
    return [max(0.0, sum(W[r][c] * v[r] for r in range(m))) for c in range(n)]

# Teacher forward pass
h1_t = relu_mv(W1, x)
y_t = relu_mv(W2, h1_t)

# Widen hidden layer 1 from n1=2 to q1=4: g1 = [0, 1, 0, 0]
g0, g1, g2 = [0, 1], [0, 1, 0, 0], [0, 1]
c = [0, 0]
for j in g1:
    c[j] += 1  # c = [3, 1] (replication counts of teacher hidden units)

U1 = [[W1[g0[k]][g1[j]] for j in range(4)] for k in range(2)]
h1_s = relu_mv(U1, x)

# Text equation (correct): divide by c[g1[k]] (input unit replication count)
U2_eq = [[(1.0 / c[g1[k]]) * W2[g1[k]][g2[j]] for j in range(2)] for k in range(4)]
y_eq = relu_mv(U2_eq, h1_s)

# Algorithm 1 pseudocode (buggy): divide by c[j] (output index j instead of g1[k])
U2_alg1 = [[(1.0 / c[j]) * W2[g1[k]][g2[j]] for j in range(2)] for k in range(4)]
y_alg1 = relu_mv(U2_alg1, h1_s)

err_eq = max(abs(a - b) for a, b in zip(y_eq, y_t))
err_alg1 = max(abs(a - b) for a, b in zip(y_alg1, y_t))
print(f"c = {c}")
print(f"Teacher y     = {[round(v, 6) for v in y_t]}")
print(f"Text eq y     = {[round(v, 6) for v in y_eq]}  max_err={err_eq:.2e}")
print(f"Algorithm 1 y = {[round(v, 6) for v in y_alg1]}  max_err={err_alg1:.6f}")
