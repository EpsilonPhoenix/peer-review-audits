# Numbers hardcoded from the paper: n = 80 items (Section 4.1), beta = 20%
# human assistance (Sections 4.3/Table 4). Table 4 accuracies:
# GPT-4 MEC+BPC 62.5%, +HITLC 73.8%; ChatGPT MEC+BPC 58.7%, +HITLC 71.3%.
n = 80
beta = 0.20
selected = beta * n
print(f"Selected for human help: {beta:.0%} of {n} = {selected:.0f} items")
print("On those items the human-majority label used as the prediction is the same")
print("majority label used as the ground truth (Sections 3.3, 4.1, 4.2), so they are correct by construction.")
for name, base_pct, hitlc_pct in [("GPT-4", 62.5, 73.8), ("ChatGPT", 58.7, 71.3)]:
    gain_items = (hitlc_pct - base_pct) * n / 100
    print(f"{name}: {base_pct}% -> {hitlc_pct}% = {hitlc_pct-base_pct:.1f} pp = {gain_items:.2f} items, less than the {selected:.0f} forced-correct items")
print("Human Average floor: on any item with a strict majority (2 or 3 of 3 annotators),")
print("at least 2 of the 3 annotators agree with the majority that includes their own vote, i.e. >= 66.7% by construction.")
