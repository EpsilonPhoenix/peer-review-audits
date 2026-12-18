# Standalone check of the Table 1 footnote claim (page 5):
# F1 is marked semi-proper when t equals the true prevalence.
# Population: 100 people with true risks in three groups.
# The correct model reports each true risk; threshold t = prevalence.

groups = [(40, 0.45), (40, 0.90), (20, 0.10)]  # (people, true risk q)
prevalence = sum(n * q for n, q in groups) / sum(n for n, q in groups)
t = prevalence

def poisson_binomial_pmf(probs):
    pmf = [1.0]
    for p in probs:
        nxt = [0.0] * (len(pmf) + 1)
        for k, prob in enumerate(pmf):
            nxt[k] += prob * (1.0 - p)
            nxt[k + 1] += prob * p
        pmf = nxt
    return pmf

def expected_f1(flagged_probs, unflagged_probs):
    # Exact expected sample F1 over all Bernoulli outcomes for 100 people.
    # F1 = 2*TP / (2*TP + FP + FN), and FP = flagged_n - TP.
    p_tp = poisson_binomial_pmf(flagged_probs)
    p_fn = poisson_binomial_pmf(unflagged_probs)
    flagged_n = len(flagged_probs)
    total = 0.0
    for tp, prob_tp in enumerate(p_tp):
        for fn, prob_fn in enumerate(p_fn):
            denom = flagged_n + tp + fn
            if denom:
                total += prob_tp * prob_fn * (2.0 * tp / denom)
    return total

def population_f1(flagged_groups):
    tp_rate = sum(n * q for n, q in flagged_groups) / 100.0
    flagged_rate = sum(n for n, q in flagged_groups) / 100.0
    return 2.0 * tp_rate / (flagged_rate + prevalence)

# Correct model at t=prevalence flags only the q=0.90 group.
true_expected = expected_f1([0.90] * 40, [0.45] * 40 + [0.10] * 20)
true_population = population_f1([(40, 0.90)])

# Incorrect model inflates the q=0.45 group above t and flags it too.
wrong_expected = expected_f1([0.45] * 40 + [0.90] * 40, [0.10] * 20)
wrong_population = population_f1([(40, 0.45), (40, 0.90)])

print(f"prevalence and threshold t = {prevalence:.6f}")
print(f"correct model: population F1 = {true_population:.6f}, exact expected F1 (100 people) = {true_expected:.6f}")
print(f"incorrect model: population F1 = {wrong_population:.6f}, exact expected F1 (100 people) = {wrong_expected:.6f}")
print(f"incorrect minus correct (population) = {wrong_population - true_population:.6f}")
print(f"incorrect minus correct (exact expected) = {wrong_expected - true_expected:.6f}")
print(f"incorrect model beats correct model: {wrong_expected > true_expected}")
