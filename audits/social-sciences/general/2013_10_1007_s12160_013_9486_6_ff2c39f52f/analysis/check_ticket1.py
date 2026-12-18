# Standalone check of Table 3 (Michie et al., BCT Taxonomy v1 paper).
# All kappa values below are hardcoded from Table 3 in the paper:
# first column = BCTs in both rounds (round1, round2), second = round1 only, third = round2 only.
both = [
    ("Pharmacological support", 0.87, 0.85),
    ("Self-monitoring of behavior", 0.82, 0.75),
    ("Restructuring of the physical environment", 0.82, 0.85),
    ("Social support (practical)", 0.78, 0.70),
    ("Behavioral practice/rehearsal", 0.78, 0.70),
    ("Problem solving/coping planning", 0.73, 0.75),
    ("Persuasive argument", 0.73, 0.60),
    ("Review behavior goal(s)", 0.69, 0.75),
    ("Goal setting (outcome)", 0.64, 0.85),
    ("Prompts/cues", 0.42, 0.70),
    ("Demonstration of the behaviour", 0.87, 0.75),
]
round1_only = [
    ("Non-specific encouragement", 0.82),
    ("Review of outcome goal", 0.78),
    ("Discrepancy between current behavior", 0.73),
    ("Self-monitoring of outcome of behavior", 0.73),
    ("Health consequences", 0.69),
    ("Feedback on behavior", 0.69),
    ("Action planning (including implementation intentions)", 0.64),
    ("Social support (general)", 0.60),
    ("Goal setting behavior", 0.56),
    ("Tailored personalized message", 0.50),
    ("Instruction on how to perform the behavior", 0.38),
]
round2_only = [
    ("Social comparison", 0.90),
    ("Material reward", 0.85),
    ("Incentive", 0.80),
    ("Monitoring outcome of behavior by others without feedback", 0.70),
]

round1_named = [(n, a) for n, a, b in both] + round1_only
round2_named = [(n, b) for n, a, b in both] + round2_only
round1_vals = [v for _, v in round1_named]
round2_vals = [v for _, v in round2_named]

print(f"round1_n={len(round1_vals)} min={min(round1_vals):.2f} max={max(round1_vals):.2f}")
print("round1_below_0.60=" + str([(n, v) for n, v in round1_named if v < 0.60]))
print(f"round1_below_0.60_count={sum(v < 0.60 for v in round1_vals)} round1_at_or_above={sum(v >= 0.60 for v in round1_vals)}")
print(f"round2_n={len(round2_vals)} min={min(round2_vals):.2f} max={max(round2_vals):.2f} below_0.60_count={sum(v < 0.60 for v in round2_vals)}")

distinct = len(both) + len(round1_only) + len(round2_only)
total_scores = len(round1_vals) + len(round2_vals)
print(f"distinct_BCTs={distinct} total_kappa_scores={total_scores} both_rounds={len(both)} round1_only={len(round1_only)} round2_only={len(round2_only)}")

latest_named = [(n, b) for n, a, b in both] + round1_only + round2_only
print(f"latest_score_at_or_above_0.60={sum(v >= 0.60 for _, v in latest_named)} latest_below={[(n, v) for n, v in latest_named if v < 0.60]}")

any_fail = []
for n, a, b in both:
    if a < 0.60 or b < 0.60:
        any_fail.append((n, a, b))
for n, v in round1_only + round2_only:
    if v < 0.60:
        any_fail.append((n, v))
print(f"any_reported_score_below_0.60={any_fail}")
print(f"distinct_passing_every_reported_score={distinct - len(any_fail)}")
print(f"scores_at_or_above_0.60={sum(v >= 0.60 for v in round1_vals + round2_vals)} of {total_scores}")
print(f"paper_round1_claim_max=0.85 paper_round1_claim_below_count=3")
