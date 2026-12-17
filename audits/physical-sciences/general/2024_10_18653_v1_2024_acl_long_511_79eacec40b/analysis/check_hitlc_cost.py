# Numbers hardcoded from the paper:
# Footnote to Section 4.3: wage $7.5/hour, 3 minutes per item, 80 items.
# HITLC uses beta = 20% and a majority of three annotators (Sections 3.3, 4.1).
# Table 4 API costs: GPT-4 MEC+BPC $6.38, ChatGPT MEC+BPC $0.34.
# Table 4 reported HITLC totals: GPT-4 $23.1, ChatGPT $18.3.
wage_per_hour = 7.5
minutes_per_item = 3
items_total = 80
cost_per_annotator_item = wage_per_hour * minutes_per_item / 60
selected_items = 0.20 * items_total
human_cost = selected_items * 3 * cost_per_annotator_item
print(f"Cost per annotator per item: ${cost_per_annotator_item:.3f}")
print(f"Full cost per annotator: {items_total} x ${cost_per_annotator_item:.3f} = ${items_total*cost_per_annotator_item:.2f}")
print(f"HITLC human cost: {selected_items:.0f} items x 3 annotators x ${cost_per_annotator_item:.3f} = ${human_cost:.2f}")
for name, api_cost, reported_total in [("GPT-4", 6.38, 23.1), ("ChatGPT", 0.34, 18.3)]:
    predicted = human_cost + api_cost
    print(f"{name}: predicted HITLC total ${human_cost:.2f} + ${api_cost:.2f} = ${predicted:.2f}; reported ${reported_total} (difference ${predicted-reported_total:.2f})")
