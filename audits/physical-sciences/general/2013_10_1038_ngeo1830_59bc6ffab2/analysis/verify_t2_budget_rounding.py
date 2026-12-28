# Internal carbon-budget rounding/accounting audit (Pg C yr^-1)
# Source: Abstract (p. 1), Inland waters (p. 4, p. 6), Coastal summary (p. 7), Fig. 3b (p. 7)

# 1. Abstract perturbation partition (p. 1)
abs_in = 1.0
abs_out = 0.4 + 0.5 + 0.1  # CO2 + sediments + open ocean
print(f"Abstract: in={abs_in:.2f}, out={abs_out:.2f}, gap={abs_in - abs_out:.2f}")

# 2. Coastal ocean summary extra anthropogenic C (p. 7)
p7_components = {"soils": 0.8, "weathering": 0.1, "sewage": 0.1, "fixation": 0.1}
p7_total = sum(p7_components.values())
print(f"p.7 summary components sum={p7_total:.2f} (vs 1.00 in Abstract & p.6)")

# 3. Fig. 3b perturbation CO2 & LOAC balance (p. 7)
# Reported text values on p. 8:
feobcc = 0.55   # freshwater + estuarine outgassing
coubcc = 0.20   # coastal ocean CO2 uptake
net_evasion = feobcc - coubcc
burial_fig3b = 0.55
open_export = 0.10
print(f"Fig.3b net CO2 evasion={net_evasion:.2f} (vs ~0.4 abstract), burial={burial_fig3b:.2f} (vs ~0.5 abstract), sum_with_open={net_evasion+burial_fig3b+open_export:.2f}")

# 4. Present-day F9 riverine export comparison (p. 4 vs p. 6)
f9_p4 = 1.00
f9_p6_lo, f9_p6_hi = 0.90, 0.95
f9_nat_p6 = 0.75
print(f"F9 p.4={f9_p4:.2f} vs p.6={f9_p6_lo:.2f}-{f9_p6_hi:.2f}; pct_inc_p6={(0.90-0.75)/0.75*100:.1f}-{(0.95-0.75)/0.75*100:.1f}% vs p.4={(f9_p4-f9_nat_p6)/f9_nat_p6*100:.1f}%")
