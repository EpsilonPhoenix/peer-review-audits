# Table 3 total justifications = 83. Paper text gives 3.5% for a category with 3 justifications
# ("in line with existing research") and 2.3% for categories with 2 justifications
# ("richness and volume of data" and "meet research design requirements").
total = 83
for count, reported in [(3, "3.5%"), (2, "2.3%")]:
    pct = 100 * count / total
    print(f"{count}/{total}*100 = {pct:.4f}% -> {pct:.1f}% to one decimal (paper reports {reported})")
