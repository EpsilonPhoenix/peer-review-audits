# Text p. 2: Canada biomass sink 'reduced by half'.
# Table 2 (p. 8), Canada row, Tg C/yr: biomass +6 -> -53.
b1, b2 = 6, -53  # Canada biomass, 1990-1999 and 2000-2007
row2 = [-53, 16, 19, 7, 21]  # biomass, deadwood, litter, soil, HWP
row1 = [6, -24, 14, 6, 23]
# Boreal biomass subtotal 2000-07 (p. 8): 69 + 84 - 53 + 20 = 120.
subtotal2 = 69 + 84 - 53 + 20
print(f"Canada biomass {b1} -> {b2} Tg C/yr (Table 2, p. 8)")
print(f"change={b2 - b1} Tg C/yr ({(b2 - b1) / b1:.1%}); halved={b1 / 2}")
print(f"2000-07 pools sum={sum(row2)} vs reported total 10")
print(f"Boreal biomass subtotal check={subtotal2} vs reported 120")
print(f"Canada total 26 -> 10 ({(10 - 26) / 26:.1%})")
print(f"ecosystem excl. HWP: {sum(row1[:4])} -> {sum(row2[:4])}")
print("Conclusion: sign reversal to a source, not 'reduced by half'.")
