# Table 10 (printed), Hypotension row.
# Total: 117 (30%); severe course Yes: 25 (63%); No: 88 (30%).
# Table footnote: outcome missing for 10 patients, so at most 46 severe and 339 non-severe.
# Percentages are whole numbers, so a reported p% means the true percentage is in [p-0.5, p+0.5).
total_count, total_pct = 117, 30
yes_count, yes_pct = 25, 63
no_count, no_pct = 88, 30
outcome_missing = 10
total_denom_min = total_count / ((total_pct + 0.5) / 100)
yes_denom_max = yes_count / ((yes_pct - 0.5) / 100)
no_denom_max = no_count / ((no_pct - 0.5) / 100)
largest_possible_total_denom = yes_denom_max + no_denom_max + outcome_missing
print(f"total denominator implied by 117 (30%) is at least {total_denom_min:.1f}")
print(f"Yes denominator implied by 25 (63%) is at most {yes_denom_max:.1f}")
print(f"No denominator implied by 88 (30%) is at most {no_denom_max:.1f}")
print(f"largest total denominator from Yes+No+10 outcome-missing = {largest_possible_total_denom:.1f}")
print(f"gap = {total_denom_min - largest_possible_total_denom:.1f} patients")
