# Standalone verification for the same-configuration inconsistency ticket.
# Numbers are hardcoded from the paper itself:
# - Section 4.2 / Table 4: ChatGPT, FairEval, one-by-one, 3 agents,
#   2 discussion turns, diverse role prompts -> Acc. 60%.
# - Section 4.3 / Figure 3: ChatGPT (Section 4 default), FairEval,
#   one-by-one, 2 discussion turns, role number 3 -> Acc. 62.5%
#   ("reaches an apex with an Acc. of 62.5% at role numbers 3 and 4").
# - Section 3.2: FairEval has 80 questions, so 1 question = 1.25 points.
N = 80
table4_pct = 60.0
figure3_pct = 62.5
table4_count = round(table4_pct / 100 * N)
figure3_count = round(figure3_pct / 100 * N)
print(
    f"Table 4 one-by-one with 3 agents: {table4_pct:.1f}% "
    f"= {table4_count} of {N} questions"
)
print(
    f"Figure 3 text at 3 roles: {figure3_pct:.1f}% "
    f"= {figure3_count} of {N} questions"
)
print(
    f"Difference = {figure3_pct - table4_pct:.1f} percentage points "
    f"= {figure3_count - table4_count} questions out of {N}"
)
print(
    "Under the configurations as described (ChatGPT, FairEval, "
    "one-by-one, 3 agents/roles, 2 discussion turns), these should "
    "be the same result."
)
