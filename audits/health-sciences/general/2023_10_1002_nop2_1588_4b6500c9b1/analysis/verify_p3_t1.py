# Self-contained verification of Cronbach's alpha > 0.70 claim vs Table 2
# Source: Pressley & Garside (2023), Nursing Open 10, 2842-2858, Table 2
instruments_below_or_eq = [
    ("Al-Hamdan et al., 2016", "Rahim organization conflict inventory II", 0.65),
    ("Hewko et al., 2015", "Job Satisfaction Scale", 0.69),
    ("Hewko et al., 2015", "Maslach Burnout Inventory", 0.65),
    ("Shacklock & Brunetto, 2011", "Importance of working", 0.65),
    ("Wang et al., 2011", "Nurse intention to stay", 0.70),
]
below = [x for x in instruments_below_or_eq if x[2] < 0.70]
at_bound = [x for x in instruments_below_or_eq if x[2] == 0.70]
for study, scale, alpha in instruments_below_or_eq:
    flag = "< 0.70" if alpha < 0.70 else "== 0.70"
    print(f"{study:28s} | {scale:42s} | alpha={alpha:.2f} ({flag})")
print(f"Strictly below 0.70: {len(below)} instruments across {len({x[0] for x in below})} studies")
print(f"At boundary 0.70 (not >0.70): {len(at_bound)} instrument")
assert len(below) == 4 and len({x[0] for x in below}) == 3
print("CONFIRMED: Table 2 reports instruments with Cronbach's alpha <= 0.70.")
