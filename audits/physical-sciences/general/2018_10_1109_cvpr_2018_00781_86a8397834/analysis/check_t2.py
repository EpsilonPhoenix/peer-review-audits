import math
# Illustrative logits (true class = 0). Variance values are hardcoded:
# sigma^2 = 1 is the equality case stated in the paper; sigma^2 = 0.075 is
# the reported final semantic-segmentation variance.
logits = [0.5, 0.2, 0.0]
true_class = 0

def softmax(z):
    m = max(z)
    e = [math.exp(x - m) for x in z]
    s = sum(e)
    return [x / s for x in e]

def exact_scaled_nll(f, var):
    z = [x / var for x in f]
    return -math.log(softmax(z)[true_class])

def unscaled_ce(f):
    return -math.log(softmax(f)[true_class])

def eq10_classification_part(f, var):
    # (1/sigma^2) * CE(unscaled logits) + log(sigma), sigma = sqrt(var)
    return unscaled_ce(f) / var + 0.5 * math.log(var)

for var in [1.0, 0.075]:
    exact = exact_scaled_nll(logits, var)
    approx = eq10_classification_part(logits, var)
    p_exact = softmax([x / var for x in logits])
    p_unscaled = softmax(logits)
    grad_exact = [(p_exact[i] - (1.0 if i == true_class else 0.0)) / var for i in range(len(logits))]
    grad_approx = [(p_unscaled[i] - (1.0 if i == true_class else 0.0)) / var for i in range(len(logits))]
    print(f"sigma^2={var}: exact scaled-softmax NLL={exact:.6f}, Eq10 part={approx:.6f}, difference={approx-exact:.6f}")
    print(f"  gradient wrt logits, exact={[round(x, 6) for x in grad_exact]}")
    print(f"  gradient wrt logits, Eq10={[round(x, 6) for x in grad_approx]}")
