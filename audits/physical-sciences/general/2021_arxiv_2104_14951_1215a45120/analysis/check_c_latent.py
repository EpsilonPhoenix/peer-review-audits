# Variance of lambda*X + (1-lambda)*Y for independent X, Y ~ N(0, I):
# Var = (lambda^2 + (1-lambda)^2) * I. Lambdas are those used in the paper.
for lam in [0.0, 0.4, 0.8, 1.0]:
    var = lam ** 2 + (1 - lam) ** 2
    print(f"lambda={lam:.1f}: variance factor={var:.2f}, sd factor={var ** 0.5:.3f}")
print("Endpoints retain unit variance; interior values used in the paper (0.4 and 0.8) do not.")
