# Standalone arithmetic check using numbers stated in the paper.
# 93 = final taxonomy size (Abstract Results / Results Step 8).
# 26 = distinct BCTs in Table 3 assessed in either reliability round (11 both + 11 round1-only + 4 round2-only).
# 2  = Table 3 BCTs flagged "b BCT not in taxonomy v1": Non-specific encouragement and Tailored personalized message
#      (Tailored is also stated in the Discussion to have been removed from the taxonomy).
# 62 = Discussion claim: BCTs for which reliability could not be assessed.
# 86 = list size stated in Results after round-1 amendments ("resulting in a list of 86 BCTs").
final_taxonomy = 93
table3_distinct_assessed = 26
flagged_not_in_final = 2
discussion_unassessed_claim = 62
post_round1_list = 86

assessed_in_final = table3_distinct_assessed - flagged_not_in_final
unassessed_in_final = final_taxonomy - assessed_in_final
print(f"assessed_in_final_taxonomy={table3_distinct_assessed}-{flagged_not_in_final}={assessed_in_final}")
print(f"unassessed_in_final_taxonomy={final_taxonomy}-{assessed_in_final}={unassessed_in_final}")
print(f"paper_claim_unassessed={discussion_unassessed_claim} discrepancy={unassessed_in_final}-{discussion_unassessed_claim}={unassessed_in_final-discussion_unassessed_claim}")
print(f"using_headline_26_anyway: 93-26={final_taxonomy-table3_distinct_assessed} (still not 62)")
print(f"implied_denominator_from_paper_claim: 26+62={table3_distinct_assessed+discussion_unassessed_claim} (no such list size is stated; post-round-1 list is {post_round1_list})")
print(f"coverage_assessed_in_final={assessed_in_final}/{final_taxonomy}={assessed_in_final/final_taxonomy:.1%}")
# Latest-kappa pass count among final-taxonomy BCTs:
# 23 distinct BCTs pass on their latest reported kappa; one of them (Non-specific encouragement, 0.82) is flagged not in taxonomy v1.
latest_pass_distinct = 23
latest_pass_not_in_final = 1
print(f"latest_kappa_pass_in_final={latest_pass_distinct}-{latest_pass_not_in_final}={latest_pass_distinct-latest_pass_not_in_final} of {assessed_in_final} assessed final BCTs")
