"""Standalone audit checks for PROBAST+AI (BMJ 2024;082505).

All numbers below are hardcoded from the paper text and Table 2.
No local files are read.

Checks:
1. Table 2 signalling-question counts: development 16, evaluation 18, total 34.
   Development by domain: 3 + 4 + 4 + 5 = 16
   Evaluation by domain:   3 + 4 + 4 + 7 = 18
2. Delphi/consensus participation arithmetic and response rates.
3. Invitation-pool arithmetic across rounds (201 -> 294 -> 299).
4. Minimum integer votes needed for the >=80% agreement threshold.
5. Sample-drift flag triage: 299 was Round 3 survey invitations;
   29 was a separate consensus-meeting invitation list.
"""
import math

# --- 1. Table 2 counts (paper: PROBAST+AI section and Table 2) ---
dev_by_domain = [3, 4, 4, 5]    # Domains 1-4, model development
eval_by_domain = [3, 4, 4, 7]   # Domains 1-4, model evaluation
dev_total = sum(dev_by_domain)
eval_total = sum(eval_by_domain)
print(f"Development signalling questions: {dev_by_domain} sum={dev_total} (paper states 16)")
print(f"Evaluation signalling questions:  {eval_by_domain} sum={eval_total} (paper states 18)")
print(f"Combined slots: {dev_total} + {eval_total} = {dev_total + eval_total} (paper states 34)")
print(f"Domain 4: development={dev_by_domain[3]} (paper states 5), evaluation={eval_by_domain[3]} (paper states 7)")
print(f"Applicability: 3 domains x 2 parts = {3*2} (paper states six, three each)")

# Shared Domains 1-3 (paper states explicitly they share the same questions):
shared = dev_by_domain[0] + dev_by_domain[1] + dev_by_domain[2]
print(f"Shared Domains 1-3 questions counted in both parts: {shared} (=3+4+4); "
      f"34 is the sum across the two parts, as the paper's own wording (16+18) states.")

# --- 2. Participation (Rounds 1-3 and consensus meeting) ---
rounds = [
    ("Round 1", 201, 95, 0),
    ("Round 2", 294, 144, 12),
    ("Round 3", 299, 131, 0),
]
for name, invited, responded, partial in rounds:
    complete = responded - partial
    print(f"{name}: invited={invited}, responded={responded}, partial={partial}, "
          f"complete={complete}, response_rate={responded/invited:.1%}, "
          f"complete_rate={complete/invited:.1%}, "
          f"min_votes_for_80pct_of_respondents={math.ceil(0.80*responded)}, "
          f"min_votes_for_80pct_of_completers={math.ceil(0.80*complete)}")

print(f"Consensus meeting: invited=29, attended=26, attendance_rate={26/29:.1%}")

# --- 3. Invitation-pool arithmetic ---
# Round 2 pool = Round 1 pool (201, all reinvited) + 93 additional invitees = 294
print(f"Round 2 pool: 201 + 93 = {201+93} (paper states 294 invited)")
# Round 3 pool = union of earlier pools (294, since Round 2 pool contains Round 1 pool) + 5 new = 299
print(f"Round 3 pool: 294 + 5 = {294+5} (paper states 299 invited)")

# --- 4. Item-count progression across rounds (paper text) ---
progression = [("Round 1 candidate items", 26),
               ("Round 2 development", 21), ("Round 2 evaluation", 22),
               ("Round 3 development", 18), ("Round 3 evaluation", 19),
               ("Pre-final/final development", 16), ("Pre-final/final evaluation", 18)]
for label, n in progression:
    print(f"{label}: {n}")
print("Progression is monotonically non-increasing within each part after Round 2 split: "
      "21->18->16 (development), 22->19->18 (evaluation)")

# --- 5. Sample-drift flag triage ---
# 299 = people invited to Delphi Round 3 survey; 29 = participants invited to
# the separate consensus meeting. Different stages/populations, not attrition.
drop = 299 - 29
print(f"Flag arithmetic: 299 - 29 = {drop}, {drop/299:.1%} lower -- but these are two different "
      f"invitation lists (Round 3 survey vs consensus meeting), so it is not a within-sample drop.")

assert dev_total == 16 and eval_total == 18 and dev_total + eval_total == 34
assert 201 + 93 == 294 and 294 + 5 == 299
print("ALL CHECKS PASS")
