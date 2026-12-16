import math

# Illustrative concrete instance of the pipeline described in the paper:
# - Section 6.1: zero biases into hidden units, identity weights here satisfy
#   that condition (W = I is an allowed special case of the claimed model).
# - Sections 1.2/5.1/6.2: images are normalised to zero mean. Represent the
#   fixed training-set centring by mu=(10,10); any positive global divisor
#   would not change the conclusion, so it is set to 1.
# - Feature = elementwise max(0, centred_image), matching noise-free ReLU.
# Claim tested (Section 6.1): rescaling raw pixels by alpha>0 leaves the
# cosine between the two feature vectors unchanged.

MU = (10.0, 10.0)
ALPHA = 2.0
FACE_A = (12.0, 10.0)
FACE_B = (12.0, 14.0)

def feature(raw, alpha=1.0, centre=True):
    out = []
    for value, mu in zip(raw, MU):
        centred = alpha * value - (mu if centre else 0.0)
        out.append(max(0.0, centred))
    return tuple(out)

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb)

a0 = feature(FACE_A)
b0 = feature(FACE_B)
a1 = feature(FACE_A, alpha=ALPHA)
b1 = feature(FACE_B, alpha=ALPHA)
cos0 = cosine(a0, b0)
cos1 = cosine(a1, b1)

# Without fixed centring, the bare zero-bias ReLU claim itself holds:
a0_nc = feature(FACE_A, centre=False)
b0_nc = feature(FACE_B, centre=False)
a1_nc = feature(FACE_A, alpha=ALPHA, centre=False)
b1_nc = feature(FACE_B, alpha=ALPHA, centre=False)

print(f"alpha={ALPHA:.1f}")
print(f"feature_A_before={a0}")
print(f"feature_B_before={b0}")
print(f"feature_A_after_raw_scaling={a1}")
print(f"feature_B_after_raw_scaling={b1}")
print(f"expected_if_equivariant_A={tuple(ALPHA * v for v in a0)}")
print(f"expected_if_equivariant_B={tuple(ALPHA * v for v in b0)}")
print(f"cosine_before={cos0:.6f}")
print(f"cosine_after_raw_scaling_with_fixed_centring={cos1:.6f}")
print(f"cosine_change={cos1-cos0:+.6f}")
print(f"cosine_without_centring_before={cosine(a0_nc, b0_nc):.6f}")
print(f"cosine_without_centring_after={cosine(a1_nc, b1_nc):.6f}")
