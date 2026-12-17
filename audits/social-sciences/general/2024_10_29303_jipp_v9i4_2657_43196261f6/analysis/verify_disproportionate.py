# Minimal counterexample consistent with the paper's own description of
# disproportionate stratified random sampling: the researcher deliberately
# gives more emphasis to a particular stratum, so stratum sample sizes need
# not be proportional to stratum population sizes.
# Inclusion probability within a stratum = sampled / stratum population.
strata = [("A", 900, 90), ("B", 100, 90)]
probs = []
for name, stratum_population, sampled in strata:
    p = sampled / stratum_population
    probs.append(p)
    print(f"stratum_{name} N={stratum_population} n={sampled} inclusion_probability={p:.2f}")

print(f"all_probabilities_equal={len(set(probs)) == 1}")
print("A disproportionate design can therefore be probability sampling with unequal chances.")
