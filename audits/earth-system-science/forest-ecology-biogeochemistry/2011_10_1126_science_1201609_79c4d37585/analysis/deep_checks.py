import math
import numpy as np

print("=== CHECK 1: Global C stock uncertainty vs biome uncertainties ===")
s_tot = 66.0
s_trop, s_bor, s_temp = 93.0, 23.0, 6.0

quad_biomes = math.sqrt(s_trop**2 + s_bor**2 + s_temp**2)
min_possible = s_trop - s_bor - s_temp  # triangle inequality (rho = -1 for both)
# Suppose cov(bor, temp) = 0, and trop is correlated with (bor+temp) with correlation rho:
s_nt = math.sqrt(s_bor**2 + s_temp**2)
# Var(T + NT) = s_trop^2 + s_nt^2 + 2*rho*s_trop*s_nt = s_tot^2
rho_needed_uncorr_nt = (s_tot**2 - s_trop**2 - s_nt**2) / (2 * s_trop * s_nt)

# Suppose rho(bor, temp) = +1 (maximizes s_nt = s_bor + s_temp = 29):
s_nt_max = s_bor + s_temp
rho_needed_max_nt = (s_tot**2 - s_trop**2 - s_nt_max**2) / (2 * s_trop * s_nt_max)

print(f"Reported total stock unc: {s_tot}")
print(f"Reported biome uncs: Tropical={s_trop}, Boreal={s_bor}, Temperate={s_temp}")
print(f"Quadrature (independent biomes): {quad_biomes:.2f} PgC")
print(f"Triangle-inequality lower bound (s_trop - s_bor - s_temp): {min_possible:.2f} PgC")
print(f"If boreal & temperate independent (sigma_NT={s_nt:.2f}), required corr(Trop, Boreal+Temp) = {rho_needed_uncorr_nt:.4f} (< -1 -> MATHEMATICALLY IMPOSSIBLE!)")
print(f"Even if boreal & temperate perfectly positively correlated (sigma_NT={s_nt_max:.2f}), required corr(Trop, Boreal+Temp) = {rho_needed_max_nt:.4f} (requires ~-0.95 correlation across disjoint continents!)")

# Also check pool uncertainties:
s_soil, s_bio, s_dw, s_lit = 30.0, 28.0, 6.0, 3.0
quad_pools = math.sqrt(s_soil**2 + s_bio**2 + s_dw**2 + s_lit**2)
lin_pools = s_soil + s_bio + s_dw + s_lit
print(f"\nReported pool uncs: Soil={s_soil}, Biomass={s_bio}, Deadwood={s_dw}, Litter={s_lit}")
print(f"Pool quadrature (independent): {quad_pools:.2f} PgC")
print(f"Pool linear sum (rho=+1):      {lin_pools:.2f} PgC")
print(f"Relative uncs of pools: soil={30/383:.4f}, bio={28/363:.4f}, dw={6/73:.4f}, lit={3/43:.4f}, tot={66/861:.4f}")
# Check what 7.665% of each pool gives:
rel = 66/861
for name, val, u in [("soil",383,30), ("bio",363,28), ("dw",73,6), ("lit",43,3)]:
    print(f"  {name}: {val} * {rel:.4f} = {val*rel:.2f} (reported {u})")

# Also check biome uncertainties if 66 came from something else:
print(f"\nWait: sqrt(93^2 + 23^2 + 6^2) = {quad_biomes:.2f} PgC (relative = {quad_biomes/861*100:.2f}%)")
print(f"Wait: what if someone used weighted average of relative uncertainties?")
print(f"  (471*0.1975 + 272*0.0846 + 119*0.0504) = {93+23+6} (no)")
print(f"  What about (93 + 23 + 6)/sqrt(3)? {(93+23+6)/math.sqrt(3):.2f}")
print(f"  What about sqrt(66^2 - 23^2 - 6^2)? {math.sqrt(66**2 - 23**2 - 6**2):.2f} (so if total=66, tropical would be ~61.6, i.e. 13.1% of 471)")
print(f"  Wait: what if tropical unc is 93 (95% CI, 1.96*sigma) while total 66 is 1-sigma? 93/1.96 = 47.4 -> sqrt(47.4^2+23^2+6^2) = 53.0 (no)")
print(f"  Wait: what if 66 is 1-sigma and 93 is 2-sigma? 93/2=46.5 -> sqrt(46.5^2+23^2+6^2)=52.2 (no)")
print(f"  What if 471±93 is 19.75%, and global = sqrt(0.55^2*0.1975^2 + ...)? No, that's relative: 96/861 = 11.15%")

print("\n=== CHECK 2: Canada biomass C sink statement (Page 2 vs Table 2) ===")
# Text p. 2: "In contrast to the large increase of biomass sinks in European Russia and northern Europe,
# the biomass C sink in Canadian managed forests was reduced by half between the two periods,
# mostly due to the biomass loss from intensified wildfires and insect outbreaks (9, 10)."
# Table 2 Canada:
# 1990-1999: Biomass = 6, Dead Wood = -24, Litter = 14, Soil = 6, HWP = 23, Total = 26 ± 6, per area = 0.11
# 2000-2007: Biomass = -53, Dead Wood = 16, Litter = 19, Soil = 7, HWP = 21, Total = 10 ± 3, per area = 0.04
print("Canada 1990-1999 Biomass:  +6 Tg C yr-1 (sink)")
print("Canada 2000-2007 Biomass: -53 Tg C yr-1 (SOURCE! Change = -59 Tg C yr-1, sign reversal, -983% relative to +6)")
print("Canada 1990-1999 Total:   +26 ± 6 Tg C yr-1")
print("Canada 2000-2007 Total:   +10 ± 3 Tg C yr-1 (change = -16 Tg C yr-1, -61.5%, reduced by more than half)")
print("NOTE: Even Canada's Biomass+DeadWood+Litter+Soil (forest ecosystem excluding HWP):")
print(f"  1990-1999 ecosystem (excl HWP): {6 - 24 + 14 + 6} = +2 Tg C yr-1")
print(f"  2000-2007 ecosystem (excl HWP): {-53 + 16 + 19 + 7} = -11 Tg C yr-1 (net source!)")

print("\n=== CHECK 3: Figure 1 vs Table 2 Tropical Regrowth Americas 2000-2007 ===")
print("Figure 1 Tropical Regrowth Americas 2000-2007: 0.83 Pg C yr-1")
print("Table 2 Tropical Regrowth Americas 2000-2007:  858 Tg C yr-1 = 0.86 Pg C yr-1")
print(f"Figure 1 sum of Tropical Regrowth 2000-2007: 0.83 + 0.27 + 0.59 = {0.83+0.27+0.59:.2f} Pg C yr-1")
print(f"Table 1 Tropical Regrowth 2000-2007:         1.72 Pg C yr-1 (Table 2: 858+271+593 = {858+271+593} -> 1723 Tg)")

print("\n=== CHECK 4: Temperate forest increase 17% vs Table 1 & Table 2 ===")
print(f"From Table 1 (0.67 -> 0.78): (0.78-0.67)/0.67 = {(0.78-0.67)/0.67*100:.2f}%")
print(f"From Table 2 (673 -> 777):   (777-673)/673    = {(777-673)/673*100:.2f}%")
print("Wait: 15.45% from unrounded Tg values vs 16.42% from rounded Pg values; neither rounds to 17%!")
print("Wait: what about per-unit-area? (1.03 - 0.91)/0.91 = 13.19%. What about 1990s-to-2000s in Table 2 Biomass? (454-345)/345 = 31.59%.")
print("What about European Russia? (199-146)/146 = 36.30% (text says 35%). From Fig 1 (0.15->0.20): 33.3%.")
print("What about US? (239-179)/179 = 33.52% (text says 33%). From Fig 1 (0.18->0.24): 33.3%.")
print("What about China? (182-135)/135 = 34.81% (text says 34%).")

print("\n=== CHECK 5: 'significant sink increase of 35% in European Russia' (p. 2) ===")
# Table 2 European Russia: 146 ± 37 vs 199 ± 50 Tg C yr-1
diff_er = 199 - 146
se_er = math.sqrt(37**2 + 50**2)
z_er = diff_er / se_er
print(f"European Russia: 146±37 -> 199±50, diff={diff_er}±{se_er:.2f}, z={z_er:.3f}")
# Notice also: US 179±34 -> 239±45: diff=60±56.4, z=1.06
# China 135±34 -> 182±45: diff=47±56.4, z=0.83
# Boreal deadwood 53 -> 132 (p. 3: 'significant sink increase')
# Note: in ecology/climatology, 'significant' often means 'substantial' unless a statistical test is claimed, AND
# the two periods share correlated inventory/method uncertainties (not independent)! So be VERY careful not to
# over-call 'significant' in prose unless it's explicitly a statistical significance claim!

print("\n=== CHECK 6: Table 3 2000-2007 Total Sinks & Global Residuals uncertainty ===")
# Table 3 2000-2007:
# Sinks: Atmosphere 4.1 ± 0.1, Ocean 2.3 ± 0.4, Terrestrial 2.3 ± 0.5
# Quadrature of Sinks: sqrt(0.1^2 + 0.4^2 + 0.5^2) = sqrt(0.01 + 0.16 + 0.25) = sqrt(0.42) = 0.6481 -> rounds to 0.6 (reported 0.7!)
# With unrounded Terrestrial (0.489): sqrt(0.01 + 0.16 + 0.489^2) = sqrt(0.4091) = 0.6396 -> rounds to 0.6!
# Even if Ocean were 0.44 and Terrestrial 0.49: sqrt(0.01 + 0.44^2 + 0.49^2) = sqrt(0.4437) = 0.666 -> rounds to 0.7!
# Wait: what is Le Quere et al. 2009 ocean sink uncertainty? Usually ±0.4 (or ±0.45?). Let's check!
print(f"Table 3 2000-2007 Sinks unc: sqrt(0.1^2 + 0.4^2 + 0.5^2) = {math.sqrt(0.01+0.16+0.25):.4f} (reported 0.7)")
print(f"Table 3 2000-2007 Resid unc from reported totals: sqrt(0.8^2 + 0.7^2) = {math.sqrt(0.64+0.49):.4f} (reported 1.0)")
print(f"Table 3 2000-2007 Resid unc from components: sqrt(0.4^2+0.7^2+0.1^2+0.4^2+0.5^2) = {math.sqrt(0.16+0.49+0.01+0.16+0.25):.4f} (reported 1.0)")
print(f"Table 3 2000-2007 Resid unc from unrounded T1/T2: sqrt(0.4^2+0.70^2+0.1^2+0.4^2+0.489^2) = {math.sqrt(0.16+0.49+0.01+0.16+0.489**2):.4f} -> rounds to 1.0!")
print("Aha! So 1.0 for 2000-2007 residual IS consistent with unrounded components (1.029 -> 1.0), whereas Total sinks 0.7 is only 0.05 above 0.648 (or 0.65 if Ocean=0.42). Very minor.")
