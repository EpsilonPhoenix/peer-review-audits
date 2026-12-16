# Standalone counterexample to the Figure 5(f) formula in the paper:
#   p(y|x1, x2) proportional to p(y|x1) * p(y|x2)
# With x1, x2 conditionally independent given y, Bayes' rule gives
#   p(y|x1,x2) proportional to p(y) * p(x1|y) * p(x2|y)
#                        proportional to p(y|x1) * p(y|x2) / p(y)
# because p(xi|y) = p(y|xi) * p(xi) / p(y). The paper's formula drops the /p(y) factor.
# Counterexample values (constructed to test the stated formula; the formula has no numbers):
prior1 = 0.9            # P(y=1)
prior0 = 0.1            # P(y=0)
lik1 = 0.18             # P(xi|y=1) for each feature value observed
lik0 = 0.9              # P(xi|y=0) for each feature value observed

# True posterior under conditional independence
true_num1 = prior1 * lik1 * lik1
true_num0 = prior0 * lik0 * lik0
true_p1 = true_num1 / (true_num1 + true_num0)

# Single-feature posteriors p(y|xi)
single_num1 = prior1 * lik1
single_num0 = prior0 * lik0
p1_given_xi = single_num1 / (single_num1 + single_num0)
p0_given_xi = 1.0 - p1_given_xi

# Paper's Figure 5(f) formula, normalised over y
paper_num1 = p1_given_xi * p1_given_xi
paper_num0 = p0_given_xi * p0_given_xi
paper_p1 = paper_num1 / (paper_num1 + paper_num0)

print(f"p(y=1|x1)={p1_given_xi:.6f}")
print(f"true_p(y=1|x1,x2)={true_p1:.6f} predicted_class={'1' if true_p1 > 0.5 else '0'}")
print(f"paper_formula_p(y=1|x1,x2)={paper_p1:.6f} predicted_class={'1' if paper_p1 > 0.5 else '0'}")
print(f"classification_flip={ (true_p1 > 0.5) != (paper_p1 > 0.5) }")
