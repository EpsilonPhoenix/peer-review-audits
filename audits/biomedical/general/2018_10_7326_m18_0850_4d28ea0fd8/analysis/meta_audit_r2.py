import math

print("=== 1. Participant & Authorship Accounting ===")
invited = 37
r1_total = 31
in_person_r1 = 16
e_delphi_r1 = 15
assert in_person_r1 + e_delphi_r1 == r1_total

# E-Delphi Round 2
e_delphi_invited = 15
e_delphi_dropout = 1
e_delphi_remaining = e_delphi_invited - e_delphi_dropout
cb_participants = 7
print(f"Conceptboard participation: {cb_participants}/{e_delphi_remaining} = {cb_participants/e_delphi_remaining:.1%}")
e_delphi_r2_scored = 11

# Round 3
r3_invited = in_person_r1 + e_delphi_r2_scored
assert r3_invited == 27
r3_withdrew = 3  # 2 in-person, 1 E-Delphi
r3_completed = r3_invited - r3_withdrew
assert r3_completed == 24
print(f"Round 3: {r3_completed}/{r3_invited} completed ({r3_withdrew} withdrew)")

# Authors + Acknowledgements reconciliation
r1_authors = [
    "KOB", "HC", "DL", "DM", "MDJP", "TH", "LW", "SH", "EAA", "CC",
    "JM1", "LS", "LH", "AA", "MGW", "CG", "SL", "CMG", "MTM", "EVL",
    "KS", "JM2", "TC", "OT"
]
in_person_authors = [
    "KOB", "HC", "DL", "MDJP", "TH", "LW", "SH", "EAA", "CC", "JM1",
    "LS", "LH", "AA", "MGW"
]
cb_authors = ["CG", "SL", "CMG", "EVL", "KS"]
e_delphi_r2_authors = ["DM", "CG", "SL", "CMG", "MTM", "EVL", "KS", "JM2", "TC", "OT"]
wg_authors = [
    "KOB", "HC", "DL", "DM", "MDJP", "TH", "LW", "SH", "EAA", "CC",
    "JM1", "LS", "LH", "AA", "CG", "SL", "MTM", "KS"
]
r3_authors = r1_authors[:]

# Acknowledged panelists
ack_in_person = ["Anna Lambrinos", "Mai Pham"]
ack_e_delphi_r2 = ["Lisa O'Malley"]
ack_cb_only = ["Peter Griffiths", "Charles Shey Wiysonge"]
ack_r1_only = ["Jill Manthorpe", "Mary Ann McColl"]

print(f"R1: {len(r1_authors)} authors + {len(ack_in_person)+len(ack_e_delphi_r2)+len(ack_cb_only)+len(ack_r1_only)} ack = {len(r1_authors)+7} (reported 31)")
print(f"In-person R2: {len(in_person_authors)} authors + {len(ack_in_person)} ack = {len(in_person_authors)+len(ack_in_person)} (reported 16)")
print(f"Conceptboard: {len(cb_authors)} authors + {len(ack_cb_only)} ack = {len(cb_authors)+len(ack_cb_only)} (reported 7/14)")
print(f"E-Delphi R2: {len(e_delphi_r2_authors)} authors + {len(ack_e_delphi_r2)} ack = {len(e_delphi_r2_authors)+len(ack_e_delphi_r2)} (reported 11)")
print(f"R3: {len(r3_authors)} authors (reported 24; withdrew = 2 in-person + 1 E-Delphi = 3)")
print(f"Working groups: {len(wg_authors)} unique authors participated across 6 groups (3-8 per group, avg 5 -> ~30 participant-slots)")

print("\n=== 2. Percentage Granularity Checks ===")
def check_pct(reported_pct, n):
    matches = []
    for k in range(n + 1):
        pct = 100.0 * k / n
        if round(pct) == reported_pct or math.floor(pct) == reported_pct or math.ceil(pct) == reported_pct:
            matches.append((k, pct))
    return matches

for label, pct, n in [
    ("R1 In-person min (item 15)", 56, 16),
    ("R1 In-person max (items 3,16,20,23)", 81, 16),
    ("R1 E-Delphi min (item 12)", 40, 15),
    ("R1 E-Delphi max (items 3,25,26)", 80, 15),
    ("R2 In-person item 7 (if n=16)", 83, 16),
    ("R2 In-person item 7 (if n=12)", 83, 12),
    ("R2 In-person item 7 (if n=18)", 83, 18),
]:
    print(f"{label}: {pct}% with n={n} -> exact matches (round/floor/ceil): {check_pct(pct, n)}")

print("\nCheck all k/16 percentages:")
print([(k, round(100*k/16, 2)) for k in range(17)])

print("\n=== 3. Item Flow Across Rounds 1, 2, 3 ===")
all_items = set(range(1, 28))
r12_essential = {1, 3, 5, 6, 8, 9, 17, 25, 26, 27}
r3_essential_claimed = {2, 4, 7, 10, 11, 14, 18, 20, 21, 24}
optional_items = {12, 19}
excluded_r1 = {13}
excluded_r3 = {15, 16, 22, 23}

union_all = r12_essential | r3_essential_claimed | optional_items | excluded_r1 | excluded_r3
assert union_all == all_items
assert len(r12_essential) == 10
assert len(r3_essential_claimed) == 10
assert len(optional_items) == 2
assert len(excluded_r1) == 1
assert len(excluded_r3) == 4
assert len(r12_essential) + len(r3_essential_claimed) + len(optional_items) + len(excluded_r1) + len(excluded_r3) == 27

print("Partition of 27 items is disjoint and exhaustive:")
print(f"  R1-2 agreed essential (10): {sorted(r12_essential)}")
print(f"  Excluded after R1 (1):      {sorted(excluded_r1)}")
print(f"  Subtotal not in R3 (11):    {sorted(r12_essential | excluded_r1)}")
print(f"  R3 essential (10):          {sorted(r3_essential_claimed)}  [NOTE: item 10 FAILED 85% in R3 per Sec 3.5!]")
print(f"  Optional (2):               {sorted(optional_items)}")
print(f"  Excluded after R3 (4):      {sorted(excluded_r3)}  [NOTE: Sec 3.5 says ONLY items 10 & 15 failed 85%!]")
print(f"  Subtotal in R3 (16):        {sorted(r3_essential_claimed | optional_items | excluded_r3)}")

print("\n=== 4. Cross-Check R1 & R2 Counts vs R1-2 Agreed Set ===")
# R1 In-person: 9/27 reached >=85%, 18 discrepant.
# Note: Sec 3.2 says item 3 had 81% (discrepant) in R1 in-person AND 80% (discrepant) in R1 E-Delphi.
# Items 25 and 26 had 80% (discrepant) in R1 E-Delphi.
# Yet items 3, 25, 26 are in r12_essential -> so they reached agreement in R2!
# In-person R2: 11 of 18 re-scored -> 10 reached >=85%, 1 (item 7) had 83%, 7 sent to WG.
# Total in-person consensus after R1+R2 = 9 + 10 = 19 items.
# E-Delphi R1: 8/27 reached >=85%, 19 discrepant.
# E-Delphi R2: 19 re-scored -> 5 reached >=85%.
# Total E-Delphi consensus after R1+R2 = 8 + 5 = 13 items.
# Intersection of in-person (19) and E-Delphi (13) could be up to 13, reported as 11.
# Check item 13: excluded after Round 1, NOT in Round 3 (11 = 10 + item 13).
# Wait: if item 13 was excluded after Round 1, was it scored in Round 2?
# In-person R1 had 9 agreed, 18 discrepant -> 11+7 = 18!
# E-Delphi R1 had 8 agreed, 19 discrepant -> 19 re-scored in R2!
# Wait: 9 + 18 = 27 AND 8 + 19 = 27!
# If item 13 was excluded after Round 1, it MUST have been one of the 9 agreed (in-person) AND 8 agreed (E-Delphi) in Round 1!
print("If item 13 was excluded after R1 and both arms still had 9+18=27 and 8+19=27:")
print("  Then item 13 MUST have reached >=85% agreement in BOTH arms in R1 (e.g. >=85% agreed with marking it Not Applicable / excluding it).")
print("  And in R1+R2, 10 essential items + item 13 = 11 items reached consensus across both arms.")
print("  Leaving 27 - 11 = 16 items for Round 3.")
