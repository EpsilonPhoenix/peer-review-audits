# Standalone check of the erasure expectations in Section 6, Assumption 3,
# of Jacovi & Goldberg (2020). The paper says erasing the most relevant parts
# is done "in expectation that the model's decision will change" and erasing
# the least relevant parts "in expectation that the model's decision will
# not change". Counterexample hardcoded here: a purely additive model (no
# interaction between features, so contributions are independent by
# construction) with its exact contributions reported. Erasure still gives
# the opposite of the stated expectation because the total is close to, or
# far from, the cutoff.

def decision(score, cutoff):
    return 1 if score > cutoff else 0

# Case 1: exact contributions 1.0 and 0.6, cutoff 1.5, input (1, 1).
weights1 = (1.0, 0.6)
cutoff1 = 1.5
x = (1, 1)
score_full = sum(w * v for w, v in zip(weights1, x))
score_erase_least = weights1[0] * x[0]  # second (least relevant) feature set to 0
score_erase_most = weights1[1] * x[1]   # first (most relevant) feature set to 0
additive1 = all(
    sum(w * v for w, v in zip(weights1, (a, b))) == weights1[0] * a + weights1[1] * b
    for a in (0, 1) for b in (0, 1)
)

# Case 2: exact contributions 5.0 and 4.0, cutoff 1.0, input (1, 1).
weights2 = (5.0, 4.0)
cutoff2 = 1.0
score2_full = sum(weights2)
score2_erase_most = weights2[1]
additive2 = all(
    sum(w * v for w, v in zip(weights2, (a, b))) == weights2[0] * a + weights2[1] * b
    for a in (0, 1) for b in (0, 1)
)

print(f"case 1 weights (exact contributions): {weights1}; cutoff: {cutoff1}")
print(f"case 1 purely additive (independent contributions): {additive1}")
print(f"case 1 full score: {score_full}; decision: {decision(score_full, cutoff1)}")
print(f"case 1 after erasing least relevant: score {score_erase_least}; decision: {decision(score_erase_least, cutoff1)}")
print(f"case 1 least-relevant erasure keeps decision: {decision(score_erase_least, cutoff1) == decision(score_full, cutoff1)}")
print(f"case 1 after erasing most relevant: score {score_erase_most}; decision: {decision(score_erase_most, cutoff1)}")
print(f"case 2 weights (exact contributions): {weights2}; cutoff: {cutoff2}")
print(f"case 2 purely additive (independent contributions): {additive2}")
print(f"case 2 full score: {score2_full}; decision: {decision(score2_full, cutoff2)}")
print(f"case 2 after erasing most relevant: score {score2_erase_most}; decision: {decision(score2_erase_most, cutoff2)}")
print(f"case 2 most-relevant erasure changes decision: {decision(score2_erase_most, cutoff2) != decision(score2_full, cutoff2)}")
