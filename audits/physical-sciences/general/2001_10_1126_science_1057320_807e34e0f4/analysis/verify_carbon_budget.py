# Standalone check of Table 1 carbon sink sums (Pg C / yr) in Pacala et al. (Science 2001)
# Note: PDF glyph '20.01' denotes '-0.01' (confirmed by prose & negative sign encoding in PDF)
low  = [0.11, 0.03, 0.00, 0.12, 0.03, 0.01, 0.04, 0.03]
high = [0.15, 0.15, 0.04, 0.13, 0.07, 0.04, 0.09, 0.04]
print("Low all 8 (apparent incl woody):", round(sum(low), 3), "reported: 0.37")
print("High all 8 (apparent incl woody):", round(sum(high), 3), "reported: 0.71")
print("Low excl woody:", round(sum(low) - low[3], 3), "reported: 0.25")
print("High excl woody:", round(sum(high) - high[3], 3), "reported: 0.58")
print("Low Sink (rows 1-6):", round(sum(low[:6]), 3), "reported: 0.30")
print("High Sink (rows 1-6):", round(sum(high[:6]), 3), "reported: 0.58")
print("Low exports (rows 7-8):", round(sum(low[6:]), 3), "reported: 0.07")
print("High exports (rows 7-8):", round(sum(high[6:]), 3), "reported: 0.13")
print("Land area 1980:", 247 + 185 + 334, "reported: 766")
print("Land area 1990:", 247 + 183 + 336, "reported: 766")
houghton_all = 0.06 + (-0.01) + 0.14 + 0.12 + 0.03
print("Houghton (8) sum:", round(houghton_all, 3), "reported: 0.15-0.35 (diff: -0.01 from rounding)")
houghton_no_woody = 0.06 + (-0.01) + 0.14 + 0.03
print("Houghton (8) excl woody:", round(houghton_no_woody, 3), "reported: 0.15-0.23")
birdsey = 0.11 + 0.18 + 0.03
print("Birdsey & Heath (12) sum:", round(birdsey, 3), "reported: 0.31 (diff: +0.01 from rounding)")
print("Fan et al. adjustments: 0.48 * 1.7 =", round(0.48 * 1.7, 3), "(reported 0.81); 0.60 * 1.4 =", round(0.60 * 1.4, 3), "(reported 0.84)")
print("Inversion cases: 3*3*3*3 =", 3*3*3*3, "(reported 81)")
