import math
# Table 13 (printed): coefficient beta, reported odds ratio, and 95% CI.
rows = [
    ("traditional baker", 0.67, 2.2, 1.2, 3.9),
    ("nasoconjunctival symptoms", 0.72, 2.3, 1.2, 4.5),
    ("asthma symptoms", 0.63, 2.0, 0.9, 4.4),
    ("shortness of breath and wheeze", 0.61, 2.3, 1.3, 3.8),
    ("work-related upper respiratory symptoms", 0.47, 1.7, 0.9, 3.1),
    ("work-related lower respiratory symptoms", 0.61, 2.2, 1.1, 4.4),
]
shrinkage = 0.89
for label, beta, or_rep, lo, hi in rows:
    print(f"{label}: beta={beta} exp(beta)={math.exp(beta):.3f} "
          f"exp(beta/0.89)={math.exp(beta/shrinkage):.3f} reported_odds_ratio={or_rep} "
          f"log(reported_OR)={math.log(or_rep):.3f} CI_centre={math.sqrt(lo*hi):.3f}")
print("shortness row: exp(0.61) and exp(0.61/0.89) are both well below the reported 2.3")
