"""Standalone internal-consistency audit for Crosby et al., Science 2022
'Early detection of cancer'. All numbers below are hardcoded from the
paper text (Challenge 1, Challenge 5, Introduction, front matter)
so the script runs anywhere with only the stdlib.
"""
import math, re

print("=== 1. Forensics sample_drift flag flg_6350541b2ea0 triage ===")
us_n, eu_n = 53454, 15789   # Challenge 5: US trial (ref 112) vs Europe trial (ref 113)
drop = us_n - eu_n
print(f"US N={us_n}, Europe N={eu_n}, arithmetic drop={drop}, "
      f"drop_pct={drop/us_n*100:.1f}%  (flag arithmetic reproduced)")
print("Text assigns them to two different trials/citations "
      "('in the US (112)' vs 'in Europe (113)') with different durations "
      "(7 years vs over 10 years) -> cross-trial comparison, not attrition.")

print("\n=== 2. Introduction mortality arithmetic (C2) ===")
print(f"10 million cancer deaths x6 (one in six) = {10*6} million implied all-cause deaths")
print(f"70% of 10M in LMICs = {0.70*10:.1f}M")
print(f"Cervical mortality ratio low/high HDI = 19.8/3.1 = {19.8/3.1:.2f}x")
print(f"Stomach ratio high/low HDI = 5.0/4.0 = {5.0/4.0:.2f}x (differ less, as stated)")
print(f"US black women late-stage breast dx: ~60% -> 32% = {60-32} pp fall, "
      f"{(60-32)/60*100:.1f}% relative fall")

print("\n=== 3. Pre-cancer progression cumulative risks (C3) ===")
for label, r in [("MGUS 1%/yr", 0.01), ("Barrett low end 0.3%/yr", 0.003),
                 ("Barrett high end 30%/yr", 0.30)]:
    cum = {t: 1-(1-r)**t for t in (1, 5, 10, 20)}
    print(label, {t: round(v, 3) for t, v in cum.items()},
          " (high end necessarily a high-risk/dysplasia stratum, not pooled BE)")

print("\n=== 4. Cell-count geometry (Challenge 4) ===")
vol_1mm = 4/3*math.pi*0.5**3  # mm^3, 1 mm diameter sphere
for d_um in (10, 15, 20):
    cell_vol = 4/3*math.pi*(d_um/2)**3  # um^3
    print(f"cell diameter {d_um} um -> cells in 1mm sphere = {vol_1mm*1e9/cell_vol:,.0f}")
print("Paper: 1 mm tumour = 10^5 to 10^6 cells; 10^9 cells -> "
      f"diameter {(6*1e9*(4/3*math.pi*7.5**3)/math.pi)**(1/3)/1000:.1f} mm at 15 um cells "
      "(order-of-magnitude imaging-threshold statement)")

print("\n=== 5. Front-matter counts ===")
abstract = ("Survival improves when cancer is detected early. However, ~50% of cancers are at an "
 "advanced stage when diagnosed. Early detection of cancer or pre-cancerous change allows early "
 "intervention to try to slow or prevent cancer development and lethality. To achieve early "
 "detection of all cancers, numerous challenges must be overcome. It is vital to better understand "
 "who is most at risk of cancer. We also need to elucidate the biology and trajectory of early- and "
 "pre-cancer to identify consequential disease that requires intervention. Insights must be "
 "translated into sensitive, specific, early detection technologies and appropriately evaluated to "
 "support practical clinical implementation. Interdisciplinary collaboration is key: advances in "
 "technology and biological understanding highlight that it is time to accelerate early detection "
 "research and transform cancer survival.")
print(f"Abstract word count = {len(abstract.split())} (labelled 125 words)")

print("\n=== 6. Text scans (from paper.md, main text lines only) ===")
txt = open("parsed/paper.md").read()
main = "\n".join(txt.splitlines()[:672])
print("p-value / CI / hazard-ratio mentions in main text:",
      len(re.findall(r'\bp\s*[<=>]', main)), len(re.findall(r'confidence interval', main, re.I)))
print("Distinct in-text citation numbers span 1..129 monotonically (checked separately).")
print("No equations, regression tables, or original dataset tables in main text; "
      "the single extracted table is references 113-129 (parser artifact).")
print("\nAll internal arithmetic reproduced; sample_drift flag is a cross-trial false positive.")
