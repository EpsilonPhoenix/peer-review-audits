# Numbers hardcoded from the paper: Methods state GPT-4-alone cases were
# "3 attempts under a single participant"; three runs were scored.
gpt_alone_participants = 1
runs = 3
cases_per_run = 6
gpt_case_scores = runs * cases_per_run
control_participants = 25
reported_difference = 15.5
reported_ci = (1.5, 29.5)
reported_p = 0.03
print(f"GPT-4-alone participants (clusters): {gpt_alone_participants}")
print(f"GPT-4-alone runs: {runs}")
print(f"Cases per run: {cases_per_run}")
print(f"GPT-4-alone case scores: {gpt_case_scores}")
print(f"Conventional-resources participants (clusters): {control_participants}")
print(f"Between-participant degrees of freedom in GPT-4-alone arm: {gpt_alone_participants - 1}")
print("Participant-level variance within GPT-4-alone arm: not estimable (0 df)")
print(f"Reported GPT-4-alone difference: {reported_difference} (95% CI {reported_ci[0]} to {reported_ci[1]}; p={reported_p})")
