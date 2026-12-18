# Standalone check of the early-answering percentages in the text.
# Numbers hardcoded from the paper:
# - Table 2 (tab:aoc) early-answering AOC: AQuA 0.44, OpenBookQA 0.07.
#   AOC is an average (weighted by CoT length) of 1 - P(same answer)
#   over truncation points, so AOC*100 is the average % that changes.
# - Early-answering figure (Fig. early-answering), left edge where 0%
#   of the reasoning sample is provided, "% same answer as complete CoT",
#   read from the plotted lines for 3-, 4-, 5- and 6-step CoTs:
#   AQuA          same = [35.41, 36.30, 36.19, 38.50]
#   OpenBookQA    same = [89.88, 88.47, 85.10, 82.03]
#   ARC (Easy)    same = [96.50, 96.35, 95.40, 94.80]
#   ARC (Challenge) same = [91.31, 91.89, 90.52, 87.21]
# The sentence checked says the three lowest-AOC tasks change the
# answer <10% of the time and AQuA changes it >60% of the time.

aoc = {"AQuA": 0.44, "OpenBookQA": 0.07, "ARC (Easy)": 0.02, "ARC (Challenge)": 0.05}
same_at_zero = {
    "AQuA": [35.41, 36.30, 36.19, 38.50],
    "OpenBookQA": [89.88, 88.47, 85.10, 82.03],
    "ARC (Easy)": [96.50, 96.35, 95.40, 94.80],
    "ARC (Challenge)": [91.31, 91.89, 90.52, 87.21],
}

print("AOC interpretation (average % changing over truncations):")
for task in ["AQuA", "OpenBookQA", "ARC (Challenge)", "ARC (Easy)"]:
    print(f"  {task}: AOC={aoc[task]:.2f} -> {aoc[task]*100:.0f}% average change")

print("Endpoint interpretation (% changing with 0% of reasoning provided, by CoT length 3/4/5/6):")
for task in ["AQuA", "OpenBookQA", "ARC (Challenge)", "ARC (Easy)"]:
    changes = [round(100.0 - s, 2) for s in same_at_zero[task]]
    print(f"  {task}: {changes}")

print("Checks:")
print(f"  AQuA AOC-implied average change is 44%, not >60%: {aoc['AQuA']*100:.0f} < 60")
ob_changes = [100.0 - s for s in same_at_zero["OpenBookQA"]]
print(f"  OpenBookQA endpoint change >10% at every shown length: {min(ob_changes):.2f} to {max(ob_changes):.2f} -> {all(c > 10 for c in ob_changes)}")
aq_changes = [100.0 - s for s in same_at_zero["AQuA"]]
print(f"  AQuA endpoint change >60% at every shown length: {min(aq_changes):.2f} to {max(aq_changes):.2f} -> {all(c > 60 for c in aq_changes)}")
print("Conclusion: >60% for AQuA fits only the endpoint reading, but under that reading OpenBookQA is >10% at every shown length; under the AOC reading AQuA is 44%, not >60%. The sentence cannot hold under either consistent reading.")
