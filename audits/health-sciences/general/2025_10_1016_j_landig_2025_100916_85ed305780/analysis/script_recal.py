import math

# --- Paper numbers (Table 1, after recalibration) hardcoded ---
ece_after, ece_lo, ece_hi = 0.017, 0.019, 0.050
oe_after = 1.000
intercept_after = 0.000
slope_after = 1.000
print(f"ECE after recalibration = {ece_after} ({ece_lo} to {ece_hi})")
print(f"ECE point inside its CI? {ece_lo <= ece_after <= ece_hi}")
print(f"O:E after = {oe_after}, calibration intercept after = {intercept_after}, slope after = {slope_after}")

# --- Demonstration of the algebra on a small illustrative sample ---
# Logistic recalibration fits logit(p_new) = a + b*logit(p_old) by maximum
# likelihood on the SAME outcomes y used for evaluation. Its score equations
# are sum(y-p_new)=0 and sum((y-p_new)*logit(p_old))=0, which force
# O:E = sum(y)/sum(p_new) = 1, offset intercept = 0 and slope = 1 in-sample.
def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def logit(p):
    return math.log(p / (1.0 - p))

def fit_logistic(X, y):
    # X: list of [1, x]; Newton iterations (stdlib only)
    a = b = 0.0
    for _ in range(100):
        g0 = g1 = h00 = h01 = h11 = 0.0
        for xi, yi in zip(X, y):
            mu = sigmoid(a + b * xi)
            r = yi - mu
            w = mu * (1.0 - mu)
            g0 += r; g1 += r * xi
            h00 += w; h01 += w * xi; h11 += w * xi * xi
        det = h00 * h11 - h01 * h01
        da = (h11 * g0 - h01 * g1) / det
        db = (-h01 * g0 + h00 * g1) / det
        a += da; b += db
        if abs(da) < 1e-12 and abs(db) < 1e-12:
            break
    return a, b

# Illustrative toy sample (mechanism demonstration only, not paper data)
p_old = [0.05, 0.10, 0.20, 0.35, 0.50, 0.65, 0.80, 0.90, 0.95, 0.30, 0.70, 0.15]
y =     [0,    0,    0,    1,    0,    1,    1,    1,    1,    0,    1,    0]
x_old = [logit(p) for p in p_old]
a, b = fit_logistic(x_old, y)
p_new = [sigmoid(a + b * xi) for xi in x_old]
print(f"toy in-sample recalibration: O:E = {sum(y)/sum(p_new):.6f}")
# calibration intercept with offset logit(p_new): solve sum(y-sigmoid(alpha+logit(p_new)))=0
alpha = 0.0
for _ in range(100):
    g = sum(yi - sigmoid(alpha + logit(pi)) for yi, pi in zip(y, p_new))
    h = sum(sigmoid(alpha + logit(pi)) * (1 - sigmoid(alpha + logit(pi))) for pi in p_new)
    step = g / h; alpha += step
    if abs(step) < 1e-12:
        break
print(f"toy in-sample calibration intercept = {alpha:.6f}")
# calibration slope: fit y ~ logit(p_new)
x_new = [logit(p) for p in p_new]
a2, b2 = fit_logistic(x_new, y)
print(f"toy in-sample calibration slope = {b2:.6f} (intercept {a2:.6f})")
