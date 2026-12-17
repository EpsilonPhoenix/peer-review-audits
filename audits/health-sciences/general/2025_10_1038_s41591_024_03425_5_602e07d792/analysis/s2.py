# Methods numbers: 64 candidate items; 26 Round 1 completers; <50% Essential rule
n_completers = 26
candidate_items = 64
# Per-item Essential counts/percentages reported in the paper for those 64 items: none
per_item_essential_rows_reported = 0
for essential_votes in (12, 13):
    pct = 100 * essential_votes / n_completers
    flag = "flagged (<50%)" if essential_votes / n_completers < 0.5 else "not flagged (>=50%)"
    print(f"{essential_votes}/{n_completers} = {pct:.1f}% -> {flag}")
print(f"Candidate items: {candidate_items}")
print(f"Per-item Essential rows reported: {per_item_essential_rows_reported}")
