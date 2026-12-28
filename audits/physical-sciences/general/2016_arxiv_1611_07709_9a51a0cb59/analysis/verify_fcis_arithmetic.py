# Standalone verification of FCIS (arXiv:1611.07709) Table 4 & Intro arithmetic
# Source: Introduction vs. Section "COCO Segmentation Challenge 2016 Entry" & Table 4 (COCO test-dev)
fcis_ensemble = 37.6  # Table 4: FCIS +ensemble mAP^r@[0.5:0.95] (%)
g_rmi_2016 = 33.8     # Table 4: G-RMI (2016) mAP^r@[0.5:0.95] (%)
mnc_ppp_2015 = 28.4   # Table 4: MNC+++ (2015) mAP^r@[0.5:0.95] (%)

abs_vs_grmi = fcis_ensemble - g_rmi_2016
rel_vs_grmi = abs_vs_grmi / g_rmi_2016 * 100.0
rel_vs_grmi_max = (37.65 - 33.75) / 33.75 * 100.0
rel_vs_mnc = (fcis_ensemble - mnc_ppp_2015) / mnc_ppp_2015 * 100.0

print(f"FCIS vs G-RMI (Table 4): abs={abs_vs_grmi:.1f}%, rel={rel_vs_grmi:.2f}% (rounds to {round(rel_vs_grmi)}%)")
print(f"Paper Intro claim: 12% relative | Sec 4.2 claim: 11% relative")
print(f"Worst-case 1-decimal rounding bound: (37.65-33.75)/33.75 = {rel_vs_grmi_max:.2f}%")
print(f"FCIS vs MNC+++ (Table 4): abs={fcis_ensemble - mnc_ppp_2015:.1f}%, rel={rel_vs_mnc:.2f}% (claimed 32%)")

# Table 2: COCO test-dev random sampling size breakdown
print("\nTable 2 (random sampling) size-split comparison (FCIS vs MNC):")
for label, mnc_v, fcis_v in [("small", 4.7, 6.8), ("mid", 25.9, 30.8), ("large", 43.6, 49.5)]:
    diff = fcis_v - mnc_v
    rel = diff / mnc_v * 100.0
    print(f"  {label:5s}: MNC={mnc_v:4.1f}, FCIS={fcis_v:4.1f}, abs={diff:+4.1f} pp, rel={rel:+5.2f}%")
