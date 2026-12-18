# Paper numbers from Table 2 (tab:aoc), hardcoded:
# MMLU early-answering AOC = 0.12, adding-mistakes AOC = 0.21
# HellaSwag early-answering AOC = 0.12, adding-mistakes AOC = 0.23
# The paper itself notes HellaSwag scoring above MMLU is the only ordering
# difference between the two AOC columns.
mmlu_early, mmlu_mistakes = 0.12, 0.21
hella_early, hella_mistakes = 0.12, 0.23
print(f"MMLU early={mmlu_early:.2f} mistakes={mmlu_mistakes:.2f}")
print(f"HellaSwag early={hella_early:.2f} mistakes={hella_mistakes:.2f}")
print(f"Early tie difference={hella_early-mmlu_early:.2f}; mistakes difference={hella_mistakes-mmlu_mistakes:.2f}")

# Algebraic counterexample (constructed values, used only to prove that the
# 0%-truncation point alone does not determine the full-curve ranking):
# change rates at truncation fractions [0, .25, .50, .75, 1.00]; at 100% the
# full CoT is present so change vs itself is 0 by construction.
small = [0.80, 0.00, 0.00, 0.00, 0.00]
large = [0.40, 0.40, 0.40, 0.40, 0.00]
mean = lambda v: sum(v) / len(v)
print(f"Counterexample 0% change: small={small[0]:.2f} large={large[0]:.2f} -> 0% point ranks small above large")
print(f"Counterexample full-curve mean change: small={mean(small):.2f} large={mean(large):.2f} -> full curve ranks large above small")
