# Standalone check of Assumption 2 in Section 6 of Jacovi & Goldberg (2020).
# The paper states: "On similar inputs, the model makes similar decisions if
# and only if its reasoning is similar" and Corollary 2 labels an
# interpretation unfaithful if it differs for similar inputs and outputs.
# Counterexample hardcoded here: a model that uses only the larger of two
# inputs. Two almost identical inputs use different inputs, reach the same
# decision, and have exact one-hot heatmaps on different features.

import math

def model(x):
    used = 0 if x[0] >= x[1] else 1  # the larger input drives the decision
    decision = 1 if x[used] > 0.9 else 0
    reasoning = f"feature {used + 1} only"
    heatmap = tuple(1.0 if i == used else 0.0 for i in range(2))
    return decision, reasoning, heatmap

a = (1.00, 0.99)
b = (0.99, 1.00)
decision_a, reasoning_a, heatmap_a = model(a)
decision_b, reasoning_b, heatmap_b = model(b)
distance = math.dist(a, b)
heatmap_dot = sum(u * v for u, v in zip(heatmap_a, heatmap_b))

print(f"input A: {a}")
print(f"input B: {b}")
print(f"input distance: {distance:.4f}")
print(f"decision A: {decision_a}; decision B: {decision_b}")
print(f"decisions identical: {decision_a == decision_b}")
print(f"reasoning A: {reasoning_a}; reasoning B: {reasoning_b}")
print(f"reasoning identical: {reasoning_a == reasoning_b}")
print(f"exact heatmap A: {heatmap_a}; exact heatmap B: {heatmap_b}")
print(f"heatmap dot product: {heatmap_dot}")
print(f"heatmaps identical: {heatmap_a == heatmap_b}")
print("similar inputs + same decision => similar reasoning: False")
print("Corollary 2 would label the exact heatmaps unfaithful: True")
