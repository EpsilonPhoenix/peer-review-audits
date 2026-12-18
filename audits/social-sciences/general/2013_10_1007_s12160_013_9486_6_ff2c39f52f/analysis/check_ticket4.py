# Standalone check of the sample sizes in the reliability reporting rule.
# Numbers hardcoded from the paper's Methods:
# Step 5 (round 1): five study-team members coded 45 intervention descriptions.
# Step 7 (round 2): team coded 40 intervention descriptions.
# The "for both rounds" paragraph in Step 7 states the reporting rule with 40 descriptions.
round1_descriptions = 45
round2_descriptions = 40
rule_descriptions_as_written = 40
round1_assessed = 22   # Results Steps 5 and 7: 22 BCTs observed >=5 times in round 1
round2_assessed = 15   # Results Steps 5 and 7: 15 BCTs observed >=5 times in round 2
both_rounds = 11       # Table 3 first column
round1_only = round1_assessed - both_rounds
print(f"round1_descriptions={round1_descriptions} round2_descriptions={round2_descriptions}")
print(f"reporting_rule_descriptions_as_written_for_both_rounds={rule_descriptions_as_written}")
print(f"round1_assessed={round1_assessed} both_rounds={both_rounds} round1_only={round1_only}")
print(f"mismatch_for_round1={round1_descriptions}-{rule_descriptions_as_written}={round1_descriptions-rule_descriptions_as_written} descriptions")
print("The 11 round-1-only BCTs in Table 3 were assessable in the 45-description round, not in 40 descriptions.")
