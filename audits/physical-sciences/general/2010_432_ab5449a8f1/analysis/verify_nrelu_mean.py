import math

# Numbers/formulas hardcoded from the paper:
# Section 2, Eq. (7): sum_i sigmoid(x-i+0.5) approximates log(1+exp(x)), i=1,2,...
# Section 2: stepped-unit variance is claimed to be sigmoid(x).
# Section 2: fast substitute is max(0, x+N(0, sigmoid(x))).

def sigmoid(z):
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    e = math.exp(z)
    return e / (1.0 + e)

def softplus(x):
    return math.log1p(math.exp(x)) if x < 0 else x + math.log1p(math.exp(-x))

def stepped_mean(x):
    total = 0.0
    for i in range(1, 10000):
        p = sigmoid(x - i + 0.5)
        total += p
        if i > 100 and p < 1e-18:
            break
    return total

def stepped_variance(x):
    total = 0.0
    for i in range(1, 10000):
        p = sigmoid(x - i + 0.5)
        total += p * (1.0 - p)
        if i > 100 and p < 1e-18:
            break
    return total

def nrelu_mean(x):
    # E[max(0, x+eps)], eps ~ N(0, sigmoid(x))
    sd = math.sqrt(sigmoid(x))
    z = x / sd
    big_phi = 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))
    phi = math.exp(-0.5 * z * z) / math.sqrt(2.0 * math.pi)
    return x * big_phi + sd * phi

for x in (-1.0, 0.0, 1.0, 2.0):
    print(
        f"x={x:.1f} stepped={stepped_mean(x):.6f} "
        f"softplus={softplus(x):.6f} nrelu_mean={nrelu_mean(x):.6f} "
        f"nrelu_minus_softplus={nrelu_mean(x)-softplus(x):+.6f}"
    )

max_stepped_gap = 0.0
max_var_gap = 0.0
max_nrelu_gap = 0.0
argmax_nrelu_gap = 0.0
for k in range(-1000, 1001):
    x = k / 100.0
    max_stepped_gap = max(max_stepped_gap, abs(stepped_mean(x) - softplus(x)))
    max_var_gap = max(max_var_gap, abs(stepped_variance(x) - sigmoid(x)))
    gap = abs(nrelu_mean(x) - softplus(x))
    if gap > max_nrelu_gap:
        max_nrelu_gap = gap
        argmax_nrelu_gap = x

print(f"max_abs_stepped_minus_softplus={max_stepped_gap:.6f}")
print(f"max_abs_stepped_variance_minus_sigmoid={max_var_gap:.6f}")
print(f"max_abs_nrelu_mean_minus_softplus={max_nrelu_gap:.6f} at_x={argmax_nrelu_gap:.2f}")
