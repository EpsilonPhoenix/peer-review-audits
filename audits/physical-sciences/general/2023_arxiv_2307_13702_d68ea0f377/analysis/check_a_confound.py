# Numbers hardcoded from the paper:
# Table 2 (tab:aoc): AQuA accuracy without CoT = 28, with CoT = 43, difference = 15.32.
# Table 2: ARC (Easy) accuracy without CoT = 96, with CoT = 96, difference = 0.77.
# Paper text: CoT changes the answer <10% for ARC (Easy)/ARC (Challenge)/OpenBookQA
# and >60% for AQuA. AQuA example choices are A-E (5 choices) in Table 1.
aqua_without = 0.28
aqua_with = 0.43
aqua_diff_points = 15.32
arc_without = 0.96
arc_with = 0.96

# Illustrative independence calculation (not a claim about the actual process):
# if the two answers were independent draws with the stated accuracies and
# wrong AQuA choices were uniform among the other 4 choices, agreement would be:
aqua_both_correct = aqua_without * aqua_with
aqua_both_wrong_same = (1 - aqua_without) * (1 - aqua_with) / 4
aqua_agree = aqua_both_correct + aqua_both_wrong_same
aqua_change = 1 - aqua_agree

# For ARC (Easy), agreement is at least the both-correct share under independence,
# regardless of how wrong answers match, so change is at most:
arc_both_correct = arc_without * arc_with
arc_max_change = 1 - arc_both_correct

# Accuracy gain alone forces some answers to change:
# P(with-CoT correct and without-CoT wrong) - P(without correct and with wrong)
# = accuracy difference, so the change rate is at least the positive difference.
print(f"AQuA independent-answer agreement={aqua_agree:.4f} change={aqua_change:.4f}")
print(f"ARC (Easy) max change under independence={arc_max_change:.4f}")
print(f"AQuA accuracy-difference lower bound on change (points)={aqua_diff_points:.2f}")
print("Paper stated change ranges: <0.10 for ARC (Easy) group, >0.60 for AQuA")
