# Toy example: identical marginal distributions of the representation (and of
# classifier predictions) in source and target, but opposite label rules.
# X/h takes values 0,1 with probability 1/2 each in BOTH domains.
# Source label y=h; target label y=1-h. DAN's Eq. (4) penalty matches only the
# marginal distributions of each layer representation, D_s^l vs D_t^l.
import math

vals = [0, 1]
probs = [0.5, 0.5]
gamma = 1.0
def kern(a, b):
    return math.exp(-((a - b) ** 2) / gamma)

def expect_kernel(probs_a, probs_b):
    return sum(pa * pb * kern(a, b) for a, pa in zip(vals, probs_a) for b, pb in zip(vals, probs_b))

ss = expect_kernel(probs, probs)   # E_s E_s k(h,h')
tt = expect_kernel(probs, probs)   # E_t E_t k(h,h')  (same marginal)
st = expect_kernel(probs, probs)   # E_s E_t k(h,h')  (same marginal)
mmd_sq = ss + tt - 2.0 * st
# Conditional difference at h=0: P_s(y=1|h=0)=0, P_t(y=1|h=0)=1.
cond_diff_h0 = abs(0.0 - 1.0)
# Source-trained classifier predicts y=h: perfect on source, always wrong on target.
acc_source = sum(p for h, p in zip(vals, probs) if h == h)  # predicted h, source label h
acc_target = sum(p for h, p in zip(vals, probs) if h == 1 - h)  # predicted h, target label 1-h
print(f"E_ss k = {ss:.6f}")
print(f"E_tt k = {tt:.6f}")
print(f"E_st k = {st:.6f}")
print(f"population MMD^2 (any kernel, identical marginals) = {mmd_sq:.6f}")
print(f"|P_s(y=1|h=0) - P_t(y=1|h=0)| = {cond_diff_h0:.1f}")
print(f"source-trained classifier accuracy: source={acc_source:.1f} target={acc_target:.1f}")
print("Prediction marginal is uniform in both domains, so fc8-score MMD is also 0.")
