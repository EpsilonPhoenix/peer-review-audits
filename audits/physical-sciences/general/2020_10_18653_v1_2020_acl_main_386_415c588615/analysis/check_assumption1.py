# Standalone check of Assumption 1 in Section 6 of Jacovi & Goldberg (2020).
# The paper states: "models will make the same predictions if and only if they
# use the same reasoning process" and Corollary 1.1 labels an interpretation
# unfaithful if it differs for models making the same decisions.
# Counterexample hardcoded here: two models agree on every input in the
# domain but compute by different operations.

def model_a(x1, x2):
    # Reasoning A: add the inputs and take the result modulo 2 (parity).
    return (x1 + x2) % 2

def model_b(x1, x2):
    # Reasoning B: look up the stored answer for this exact input pair.
    table = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}
    return table[(x1, x2)]

domain = [(0, 0), (0, 1), (1, 0), (1, 1)]
predictions_a = [model_a(x1, x2) for x1, x2 in domain]
predictions_b = [model_b(x1, x2) for x1, x2 in domain]

reasoning_a = "compute (x1 + x2) mod 2"
reasoning_b = "look up the stored answer for (x1, x2)"
# A faithful report of each model's actual computation differs between them.
interpretation_a = reasoning_a
interpretation_b = reasoning_b

print(f"domain: {domain}")
print(f"model A predictions: {predictions_a}")
print(f"model B predictions: {predictions_b}")
print(f"predictions identical on every input: {predictions_a == predictions_b}")
print(f"reasoning A: {reasoning_a}")
print(f"reasoning B: {reasoning_b}")
print(f"reasoning processes identical: {reasoning_a == reasoning_b}")
print(f"faithful process reports identical: {interpretation_a == interpretation_b}")
print("same predictions => same reasoning: False")
print("Corollary 1.1 would still label the differing reports unfaithful: True")
