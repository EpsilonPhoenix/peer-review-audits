# Standalone check of the Section 7 pigeonhole claim in Jacovi & Goldberg (2020).
# The paper says an interpretation "by definition loses information" and that
# "By the pigeonhole principle, there will be inputs with deviation".
# A forced collision needs fewer interpretation codes than distinct reasonings.
# Hardcoded counterexample: a linear model's exact weights are a lossless
# interpretation of its reasoning (no compression is forced).
weights = (2.0, -1.0, 0.5)
inputs = [(1, 0, 2), (0, 1, 1), (3, -2, 4), (-1, 2, 0)]

def score(x, w):
    return sum(wi * xi for wi, xi in zip(w, x))

model_scores = [score(x, weights) for x in inputs]
# The explanation returns the exact weights, so it encodes the reasoning losslessly.
interpretation_scores = [score(x, weights) for x in inputs]
deviations = [abs(a - b) for a, b in zip(model_scores, interpretation_scores)]
print(f"model scores: {model_scores}")
print(f"interpretation scores: {interpretation_scores}")
print(f"max deviation: {max(deviations)}")

reasonings = [(2.0, -1.0, 0.5), (1.0, 1.0, 1.0), (-0.5, 2.0, 1.5), (0.0, 0.0, 3.0)]
interpretation_codes = 8
print(f"distinct reasonings: {len(set(reasonings))}")
print(f"interpretation codes available: {interpretation_codes}")
print(f"premise |I| < |R| needed for a forced collision: {interpretation_codes < len(set(reasonings))}")
print("forced deviation in this lossless case: False")
