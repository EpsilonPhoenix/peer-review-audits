# Standalone recomputation for Appendix A localisation, Tables 8-10.
# Numbers hardcoded from the paper tables (no local file reads).
# Table 8 (GT-class, simplified protocol): 1st/2nd FC SCR 36.4, PCR 34.3; all PCR 33.1
t8_fc_scr, t8_fc_pcr, t8_all_pcr = 36.4, 34.3, 33.1
print(f"Table8 PCR vs SCR (1st/2nd FC): {t8_fc_scr - t8_fc_pcr:.1f} pp lower for PCR")
print(f"Table8 all vs FC-only (PCR): {t8_fc_pcr - t8_all_pcr:.1f} pp lower for all-layers")
print(f"Table8 best tested is all/PCR 33.1 (min of {t8_fc_scr}, {t8_fc_pcr}, {t8_all_pcr}): {min(t8_fc_scr, t8_fc_pcr, t8_all_pcr)}")

# Table 9 (top-5 localisation): val/test
t9 = {
    "256/256": (29.5, None),
    "384/384": (28.2, 26.7),
    "384/352,384": (27.5, None),
    "fusion 256/256 + 384/352,384": (26.9, 25.3),
}
print(f"Table9 multi-scale val gain 384/384 -> 384/352,384: {t9['384/384'][0]-t9['384/352,384'][0]:.1f} pp")
print(f"Table9 fusion val gain over best component (27.5): {t9['384/352,384'][0]-t9['fusion 256/256 + 384/352,384'][0]:.1f} pp")
print(f"Table9 fusion val gain over 256/256 component (29.5): {t9['256/256'][0]-t9['fusion 256/256 + 384/352,384'][0]:.1f} pp")
print(f"Table9 fusion test vs only single-model test reported in Table 9 (384/384, 26.7): {t9['384/384'][1]-t9['fusion 256/256 + 384/352,384'][1]:.1f} pp")

# Table 10 (top-5 test): VGG 25.3, GoogLeNet 26.7, OverFeat 29.9, Krizhevsky 34.2; VGG val 26.9
t10_test = {"VGG": 25.3, "GoogLeNet": 26.7, "OverFeat": 29.9, "Krizhevsky": 34.2}
for k, v in t10_test.items():
    if k != "VGG":
        print(f"Table10 VGG beats {k} by {v - t10_test['VGG']:.1f} pp ({v} vs {t10_test['VGG']})")
print(f"Table10 VGG val/test match Table9 fusion val/test: {26.9 == t9['fusion 256/256 + 384/352,384'][0] and 25.3 == t9['fusion 256/256 + 384/352,384'][1]}")
print(f"Ranking Table10 ascending error: {sorted(t10_test, key=t10_test.get)}")
# PCR output dimension sanity: 1000 classes x 4 coords
print(f"PCR output dim check: 1000*4 = {1000*4} (paper states 4000-D vs SCR 4-D)")
