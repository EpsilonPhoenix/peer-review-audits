"""Scratch checks for Murdoch et al. 2019 (conceptual review, no tables).

All numbers hardcoded from paper.md Figure 3 and text.
"""
import math

# Figure 3 replicated rule list (Letham et al ref 39), n=12,586 stated in Sec 4B
rules = [
    ("hemiplegia and age > 60", 58.9, 53.8, 63.8),
    ("cerebrovascular disorder", 47.8, 44.8, 50.7),
    ("transient ischaemic attack", 23.8, 19.5, 28.4),
    ("occlusion and stenosis carotid w/o infarction", 15.8, 12.2, 19.6),
    ("altered consciousness and age > 60", 16.0, 12.2, 20.2),
    ("age <= 70", 4.6, 3.9, 5.4),
    ("else", 8.7, 7.9, 9.6),
]
print(f"rule count = {len(rules)}  (text claims 'only seven if-then statements')")

total_implied_n = 0.0
for name, p_pct, lo, hi in rules:
    p = p_pct/100; lo_p=lo/100; hi_p=hi/100
    contains = lo_p <= p <= hi_p
    midpoint = (lo+hi)/2
    # Wald-implied n from interval half-width: half = 1.96*sqrt(p(1-p)/n)
    half = (hi-lo)/2/100
    se = half/1.96
    n_imp = p*(1-p)/(se*se) if se>0 else float('inf')
    total_implied_n += n_imp
    print(f"{name:45s} p={p_pct:5.1f} CI=({lo}-{hi}) contains={contains} "
          f"midpoint={midpoint:.2f} dev={p_pct-midpoint:+.2f}pp implied_n~{n_imp:.0f}")

# monotonic decreases between successive partition groups?
diffs = [rules[i][1]-rules[i+1][1] for i in range(len(rules)-1)]
print("successive differences (pp):", [round(d,1) for d in diffs])
print("non-monotonic steps (negative diff):", [(i+1, round(d,1)) for i,d in enumerate(diffs) if d<0])
print(f"sum Wald-implied n ~ {total_implied_n:.0f} vs stated total 12586; ratio={total_implied_n/12586:.3f}")
print("Note: groups are disjoint 'else-if' partitions, so non-monotonicity is not impossible;")
print("Bayesian credible intervals need not be Wald/symmetric, so implied-n is only a plausibility bound.")

# Harvard example: only coef -0.418, p<0.001 given; no SE/t/df -> statcheck impossible
coef=-0.418
print(f"\nHarvard coef={coef}; p<0.001 stated without SE -> |z| would need >3.291 => SE < {abs(coef)/3.291:.4f} for consistency; no internal contradiction checkable (no SE reported).")

# GA2M equation [1] parsed as sum_{i!=j} fij(xi,xj): ordered pairs double-count each unordered pair
# If fij symmetric, sum_{i!=j} counts (i,j) and (j,i) separately.
pairs_unordered = [(0,1),(0,2),(1,2)]
ordered = [(i,j) for i in range(3) for j in range(3) if i!=j]
print(f"\nUnordered pairs for 3 vars={len(pairs_unordered)}, ordered i!=j pairs={len(ordered)} -> factor 2 if fij symmetric and both orders summed.")
print("This is a notational ambiguity in Eq.[1] as parsed, not a numeric result; fitted fij can absorb factor 1/2.")

# Other reproduced numbers inventory (no denominators/SE to verify)
print("\nOther numbers with no checkable denominator/SE in text: 14199 pneumonia patients/46 features (ref44),")
print("80% accuracy gene-gene (ref20), 18 models DeepTune (ref24), 21 patterns (ref51) - all attributed to cited studies, not authors' analyses.")
