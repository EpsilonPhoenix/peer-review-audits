# Standalone feasibility check for prevalence- and bias-adjusted kappa (PABAK, Byrt et al. cited as ref 36).
# For a binary present/absent judgement, PABAK = 2*Po - 1 where Po = agreements / N double-coded descriptions.
# Round 1: N=45 descriptions (Methods Step 5). Round 2: N=40 descriptions (Methods Step 7).
# All reported Table 3 kappa values are hardcoded below.
round1 = [
    ("Pharmacological support", 0.87), ("Self-monitoring of behavior", 0.82),
    ("Restructuring of the physical environment", 0.82), ("Social support (practical)", 0.78),
    ("Behavioral practice/rehearsal", 0.78), ("Problem solving/coping planning", 0.73),
    ("Persuasive argument", 0.73), ("Review behavior goal(s)", 0.69),
    ("Goal setting (outcome)", 0.64), ("Prompts/cues", 0.42),
    ("Demonstration of the behaviour", 0.87), ("Non-specific encouragement", 0.82),
    ("Review of outcome goal", 0.78), ("Discrepancy between current behavior", 0.73),
    ("Self-monitoring of outcome of behavior", 0.73), ("Health consequences", 0.69),
    ("Feedback on behavior", 0.69), ("Action planning", 0.64),
    ("Social support (general)", 0.60), ("Goal setting behavior", 0.56),
    ("Tailored personalized message", 0.50), ("Instruction on how to perform the behavior", 0.38),
]
round2 = [
    ("Pharmacological support", 0.85), ("Self-monitoring of behavior", 0.75),
    ("Restructuring of the physical environment", 0.85), ("Social support (practical)", 0.70),
    ("Behavioral practice/rehearsal", 0.70), ("Problem solving/coping planning", 0.75),
    ("Persuasive argument", 0.60), ("Review behavior goal(s)", 0.75),
    ("Goal setting (outcome)", 0.85), ("Prompts/cues", 0.70),
    ("Demonstration of the behaviour", 0.75), ("Social comparison", 0.90),
    ("Material reward", 0.85), ("Incentive", 0.80),
    ("Monitoring outcome of behavior by others without feedback", 0.70),
]

def attainable(reported, n):
    out = []
    for agreements in range(n + 1):
        pabak = 2 * agreements / n - 1
        if round(pabak, 2) == reported:
            out.append(agreements)
    return out

for label, data, n in [("round1", round1, 45), ("round2", round2, 40)]:
    bad = [(name, v) for name, v in data if not attainable(v, n)]
    print(f"{label} n_descriptions={n} feasible={len(data)-len(bad)}/{len(data)} infeasible={bad}")

neighbours = []
for agreements in range(46):
    pabak = 2 * agreements / 45 - 1
    if round(pabak, 2) in (0.47, 0.50, 0.51):
        neighbours.append((agreements, round(pabak, 4), round(pabak, 2)))
print(f"round1 values near 0.50 (agreements, exact PABAK, rounded): {neighbours}")
print("Tailored personalized message reported 0.50 has no integer agreement count out of 45; nearest attainable rounded values are 0.47 and 0.51, both still below 0.60.")
