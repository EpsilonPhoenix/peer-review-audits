"""Comprehensive quantitative audit of PRISMA-ScR manuscript (10.7326/M18-0850)."""

from fractions import Fraction
import json
import re
from pathlib import Path

ROOT = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_7326_m18_0850_4d28ea0fd8")
PAPER_MD = (ROOT / "parsed" / "paper.md").read_text()

print("=== 1. FORENSICS FLAG TRIAGE (flg_678e134d6d94) ===")
# Locate '259' in paper.md
for idx, line in enumerate(PAPER_MD.splitlines(), 1):
    if "259" in line:
        start = max(1, idx - 3)
        end = min(len(PAPER_MD.splitlines()), idx + 3)
        print(f"Match around line {idx}:")
        for j in range(start, end + 1):
            print(f"  {j}: {PAPER_MD.splitlines()[j-1]}")

print("\n=== 2. PARTICIPANT ACCOUNTING ===")
# Count authors in Contributions & Acknowledgements
r1_authors = [
    "KOB", "HC", "DL", "DM", "MDJP", "TH", "LW", "SH", "EAA", "CC", "JM1",
    "LS", "LH", "AA", "MGW", "CG", "SL", "CMG", "MTM", "EVL", "KS", "JM2", "TC", "OT"
]
# Note: two authors have initials JM: Jessie McGowan (p) and Jo Moriarty (aa)
r2_inperson_authors = [
    "KOB", "HC", "DL", "MDJP", "TH", "LW", "SH", "EAA", "CC", "JM1",
    "LS", "LH", "AA", "MGW"
]
conceptboard_authors = ["CG", "SL", "CMG", "EVL", "KS"]
r2_edelphi_authors = ["DM", "CG", "SL", "CMG", "MTM", "EVL", "KS", "JM2", "TC", "OT"]
wg_authors = [
    "KOB", "HC", "DL", "DM", "MDJP", "TH", "LW", "SH", "EAA", "CC", "JM1",
    "LS", "LH", "AA", "CG", "SL", "MTM", "KS"
]
r3_authors = [
    "KOB", "HC", "DL", "DM", "MDJP", "TH", "LW", "SH", "EAA", "CC", "JM1",
    "LS", "LH", "AA", "MGW", "CG", "SL", "CMG", "MTM", "EVL", "KS", "JM2", "TC", "OT"
]
# Acknowledgements:
# Anna Lambrinos: R1 + in-person meeting (R2)
# Mai Pham: R1 + in-person meeting (R2)
# Lisa O'Malley: R1 + E-Delphi R2
# Peter Griffiths: R1 + Conceptboard
# Charles Shey Wiysonge: R1 + Conceptboard
# Jill Manthorpe: R1
# Mary Ann McColl: R1
ack_r1 = ["Anna Lambrinos", "Mai Pham", "Lisa O'Malley", "Peter Griffiths",
          "Charles Shey Wiysonge", "Jill Manthorpe", "Mary Ann McColl"]
ack_inperson = ["Anna Lambrinos", "Mai Pham"]
ack_edelphi_r2 = ["Lisa O'Malley"]
ack_conceptboard = ["Peter Griffiths", "Charles Shey Wiysonge"]

print(f"Total authors in Contributions scoring R1: {len(r1_authors)}")
print(f"Total acknowledged R1 participants: {len(ack_r1)}")
print(f"R1 total (authors + ack): {len(r1_authors) + len(ack_r1)} (Reported: 31)")
print(f"In-person R2 (authors + ack): {len(r2_inperson_authors)} + {len(ack_inperson)} = {len(r2_inperson_authors) + len(ack_inperson)} (Reported: 16)")
print(f"E-Delphi R1 (31 - 16): {31 - 16} (Reported: 15)")
print(f"Conceptboard (authors + ack): {len(conceptboard_authors)} + {len(ack_conceptboard)} = {len(conceptboard_authors) + len(ack_conceptboard)} (Reported: 7/14 = 50%, 1 dropout from 15)")
print(f"E-Delphi R2 scoring (authors + ack): {len(r2_edelphi_authors)} + {len(ack_edelphi_r2)} = {len(r2_edelphi_authors) + len(ack_edelphi_r2)} (Reported: 11)")
print(f"Invited to R3 (16 in-person + 11 E-Delphi): {16 + 11} (Reported: 27)")
print(f"Completed R3 (authors): {len(r3_authors)} (Reported: 24)")
print(f"Withdrew before R3: 27 - 24 = {27 - 24} (Reported: 3; 2 in-person [Lambrinos, Pham] + 1 E-Delphi [O'Malley])")
print(f"Working group unique authors: {len(wg_authors)}; 6 groups, range 3-8, avg 5 => total group-seats ~ 30 (people can be in >1 WG)")
print(f"Total listed authors on title page: 28 (2 leads ACT/SES + 2 coordinators EL/WZ + 24 panel members)")
print(f"Abstract says: '26-member expert panel' vs 24 panel members (+2 leads = 26) or 31 R1 / 27 R3 / 24 all-3-rounds")

print("\n=== 3. DISCRETE PERCENTAGE FEASIBILITY CHECKS ===")
def check_pct(label, reported_pct, n):
    """Check if round(100*k/n) == reported_pct for any integer k in 0..n."""
    matches = []
    nearest = None
    min_err = 999
    for k in range(n + 1):
        val = 100.0 * k / n
        if round(val) == reported_pct or int(val + 0.5) == reported_pct:
            matches.append((k, val))
        err = abs(val - reported_pct)
        if err < min_err:
            min_err = err
            nearest = (k, val)
    status = "POSSIBLE" if matches else "IMPOSSIBLE"
    print(f"[{status}] {label}: reported={reported_pct}%, n={n} | exact rounded matches={matches} | nearest={nearest[0]}/{n}={nearest[1]:.2f}%")

# Round 1 in-person (n=16): 56% and 81%
check_pct("R1 in-person min (item 15)", 56, 16)
check_pct("R1 in-person max (items 3,16,20,23)", 81, 16)
# Round 1 E-Delphi (n=15): 40% and 80%
check_pct("R1 E-Delphi min (item 12)", 40, 15)
check_pct("R1 E-Delphi max (items 3,25,26)", 80, 15)
# Round 2 in-person (n=16): item 7 = 83%
check_pct("R2 in-person item 7", 83, 16)
# What denominators CAN yield 83% (round(100*k/n)==83) for n <= 16?
valid_for_83 = [(k, n, 100*k/n) for n in range(1, 17) for k in range(n+1) if round(100*k/n) == 83]
print(f"   Denominators n<=16 yielding 83%: {valid_for_83}")
# Round 2 E-Delphi Conceptboard: 50% (7/14)
check_pct("R2 E-Delphi Conceptboard", 50, 14)

print("\n=== 4. CHECKLIST ITEM ACCOUNTING ACROSS ROUNDS 1, 2, 3, AND TABLE 1 ===")
all_items = set(range(1, 28))
sec37_r12_agreed = {1, 3, 5, 6, 8, 9, 17, 25, 26, 27}
sec37_r3_agreed = {2, 4, 7, 10, 11, 14, 18, 20, 21, 24}
sec37_optional = {12, 19}
sec37_excl_r1 = {13}
sec37_excl_r3 = {15, 16, 22, 23}

sets = {
    "R1-R2 agreed (essential)": sec37_r12_agreed,
    "R3 agreed (essential)": sec37_r3_agreed,
    "Optional": sec37_optional,
    "Excluded after R1": sec37_excl_r1,
    "Excluded after R3": sec37_excl_r3,
}
union = set()
for name, s in sets.items():
    print(f"  {name}: count={len(s)}, items={sorted(s)}")
    overlap = union & s
    if overlap:
        print(f"    OVERLAP DETECTED: {overlap}")
    union |= s

print(f"  Total covered: {len(union)} / 27, missing={sorted(all_items - union)}")

# Check consistency between Section 3.5 and Section 3.7
print("\n--- Cross-check Section 3.5 vs Section 3.7 ---")
r3_items_from_sec37 = all_items - sec37_r12_agreed - sec37_excl_r1
print(f"Items NOT in R1-R2 agreed (10) and NOT excluded after R1 (1): count={len(r3_items_from_sec37)}, items={sorted(r3_items_from_sec37)}")
print(f"Sec 3.5 says: 'the 11 items that reached consensus during either round one or round two across both the in-person and E-Delphi arms were not included. The survey focused on the remaining 16 items'")
print(f"  -> Notice 10 (R1-R2 agreed) + 1 (item 13 excluded after R1) = 11 items excluded from R3.")
print(f"  -> Remaining 16 items in R3: {sorted(r3_items_from_sec37)}")
print(f"Sec 3.5 says: 'Two of the 16 applicable items failed to meet the 85% agreement threshold; items 10 (data collection process) and 15 (risk of bias across studies). Item 15 was subsequently removed from the checklist, though item 10 was retained but revised...'")
print(f"  -> Check item 10 in Sec 3.7: item 10 IS listed in 'the 10 items that were agreed upon in round 3 (2,4, 7,10,11,14,18,20,21,24)'!")
print(f"     CONTRADICTION: Sec 3.5 explicitly states item 10 FAILED to meet the 85% agreement threshold in Round 3 and was retained after revision, yet Sec 3.7 lists item 10 among 'the 10 items that were agreed upon in round 3'!")
print(f"  -> Check items 16, 22, 23: they are in the 16 R3 items, NOT listed among the 2 items that failed the 85% threshold (only 10 & 15 failed), yet Sec 3.7 states items 15, 16, 22, 23 were 'excluded after round 3'!")
print(f"  -> Check item 13: Sec 2.3 states 'we did not include a provision for agreement on exclusion (i.e., 85% scoring values of 1 or 2 on the Likert scale)', yet Sec 3.5 calls all 11 items omitted from R3 'the 11 items that reached consensus during either round one or round two across both the in-person and E-Delphi arms' while Sec 3.7 says item 13 was 'excluded after round 1' (leaving only 10 items that reached agreement in rounds 1 and 2)!")

# Check Round 1 discrepant items vs Round 2 & Section 3.7
# In R1:
#   In-person: 9/27 agreed (18 discrepant). Discrepant included items 3, 15, 16, 20, 23 (explicitly named).
#   E-Delphi: 8/27 agreed (19 discrepant). Discrepant included items 3, 12, 25, 26 (explicitly named).
# In R2:
#   In-person: 11/18 re-scored -> 10 agreed (item 7 = 83% did not). Total agreed in-person after R1+R2 = 9 + 10 = 19.
#   E-Delphi: 19 discrepant re-scored -> 5 agreed. Total agreed E-Delphi after R1+R2 = 8 + 5 = 13.
# Wait: items 1, 3, 5, 6, 8, 9, 17, 25, 26, 27 = 10 items agreed in R1-R2 across BOTH arms!
# Wait: in E-Delphi R1, items 3, 25, 26 were DISCREPANT (80%), so all 3 of {3, 25, 26} must have been among the 5 items that reached 85% in E-Delphi R2! That's feasible (3 <= 5).
# And 10 <= min(19, 13) = 13! And if 11 items reached consensus across both arms (10 + item 13), 11 <= 13 is also mathematically possible if item 13 somehow reached consensus to exclude in both arms, EXCEPT wait: in R1 E-Delphi, 19 discrepant items were re-scored in R2!
print("\n--- Check Round 1 -> Round 2 item 13 exclusion vs E-Delphi 19 discrepant items ---")
print("E-Delphi R1: 8 of 27 met 85% threshold -> 27 - 8 = 19 discrepant items.")
print("E-Delphi R2: 'Eleven individuals completed the second scoring exercise of the 19 discrepant items'")
print("  -> If item 13 was excluded AFTER ROUND 1, then either:")
print("     (a) item 13 was among the 8 items that met >=85% agreement for INCLUSION in E-Delphi R1 (contradicting exclusion after R1), OR")
print("     (b) item 13 was among the 19 discrepant items re-scored in E-Delphi R2 (contradicting 'excluded after round 1')!")
print("In-person R1: 9 of 27 reached agreement -> 27 - 9 = 18 discrepant items.")
print("In-person R2: 'Of the 18 discrepant items from round 1, 11 were re-scored after discussion... For the remaining seven items, the group felt that notable changes to the items were required, which formed the basis of action by the working groups.'")
print("  -> Same dilemma for in-person arm: 9 agreed + 11 re-scored + 7 sent to working groups = 27! Where was item 13 if it was 'excluded after round 1'?!")

print("\n=== 5. CHECK TABLE 1 AGAINST SECTION 3.7 ===")
tables = {}
for i in (1, 2, 3):
    t = json.loads((ROOT / "parsed" / "tables" / f"table_{i}.json").read_text())
    tables[i] = t

items_in_table = {}
for i in (1, 2, 3):
    for row in tables[i]["rows"]:
        # find item number
        non_empty = [c.strip() for c in row if c.strip()]
        item_num = None
        for c in non_empty:
            if c.isdigit() and 1 <= int(c) <= 27:
                item_num = int(c)
                break
        if item_num is not None:
            items_in_table[item_num] = " | ".join(non_empty)

print(f"Items found in Table 1 (across table_1..3): {len(items_in_table)} -> {sorted(items_in_table.keys())}")
na_items = [k for k, v in items_in_table.items() if "Not applicable" in v]
opt_items = [k for k, v in items_in_table.items() if "If done," in v]
print(f"'Not applicable' items in Table 1: {na_items} (Sec 3.7 excluded: {sorted(sec37_excl_r1 | sec37_excl_r3)})")
print(f"'If done,' (optional) items in Table 1: {opt_items} (Sec 3.7 optional: {sorted(sec37_optional)})")
print(f"Essential items in Table 1: {27 - len(na_items) - len(opt_items)} (Sec 3.7: 20)")
