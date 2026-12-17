# Standalone check of the Figure S1 caption percentage conversion.
# Table S1 accuracies hardcoded exactly as printed; caption claims 3.8% (1/class) and 4.4% (2/class).
table = {1: 0.00379, 2: 0.00444}
caption_claimed_percent = {1: 3.8, 2: 4.4}
chance_percent = 100 * (1 / 1000)
print(f"chance_percent_1000classes = {chance_percent:.3f}")
for n in [1, 2]:
    acc = table[n]
    actual_percent = acc * 100
    claimed = caption_claimed_percent[n]
    print(
        f"n={n} table_accuracy={acc:.5f} actual_percent={actual_percent:.3f} "
        f"caption_percent={claimed:.1f} claimed_divided_by_actual={claimed/actual_percent:.1f} "
        f"accuracy_divided_by_chance={acc/(1/1000):.2f}"
    )
