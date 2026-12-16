# Standalone check that UC3 / Table 2 is not defined by the paper text alone.
# Paper Table 2 (hardcoded): correct model at N=2 has R2 = -16.1555357,
# cnSMAPE = 0.3419595; wrong model at N=20 has R2 = -4.583919e10, cnSMAPE = 0.5.
# Paper defines actual values as (i, i + N(i)) but never gives the noise
# values N(i), their distribution, or a seed. It also calls the wrong model
# "the 10-th degree polynomial exactly passing through the points ri for
# 1 <= i <= 10".

def correct_metrics(eps):
    # eps[i-1] is the undisclosed noise N(i); actual = i + eps, correct
    # prediction (model T) = i. Metrics follow the paper's Eq. (3) and Eq. (10).
    ys = [i + eps[i - 1] for i in range(1, len(eps) + 1)]
    ps = [float(i) for i in range(1, len(eps) + 1)]
    mean_y = sum(ys) / len(ys)
    sst = sum((y - mean_y) ** 2 for y in ys)
    sse = sum((y - p) ** 2 for y, p in zip(ys, ps))
    r2 = 1 - sse / sst
    smape = sum(abs(p - y) / ((abs(p) + abs(y)) / 2) for y, p in zip(ys, ps)) / len(ys)
    cn_smape = 1 - smape / 2
    return r2, cn_smape

print("Table 2 correct model, N=2: R2 = -16.1555357 cnSMAPE = 0.3419595 (paper)")
for label, eps in [
    ("no noise [0.0, 0.0]", [0.0, 0.0]),
    ("noise [+0.1, -0.1]", [0.1, -0.1]),
    ("noise [-0.4, -0.7]", [-0.4, -0.7]),
]:
    r2, cn = correct_metrics(eps)
    print(label, "correct-model N=2: R2 =", round(r2, 7), "cnSMAPE =", round(cn, 7))

# Degree point: for any values at x = 1..10, adding a multiple of
# g(x) = prod_{i=1}^{10} (x - i) does not change the values at x = 1..10,
# so a degree-10 interpolant through 10 points is not unique.
def g(x):
    result = 1
    for i in range(1, 11):
        result *= x - i
    return result

print("g(1..10) =", [g(i) for i in range(1, 11)])
print("g(11) =", g(11))
print("Degree-9 interpolant through 10 points is unique; degree-10 family differs at x=11 by multiples of", g(11))
