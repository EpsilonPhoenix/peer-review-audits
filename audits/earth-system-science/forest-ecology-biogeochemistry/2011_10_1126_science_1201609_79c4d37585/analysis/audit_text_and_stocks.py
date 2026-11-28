import math

print("=" * 80)
print("TEXT & STOCKS NUMERICAL AUDIT")
print("=" * 80)

def quad(*xs):
    return math.sqrt(sum(x*x for x in xs))

# 1. Global C stocks (Page 1-2)
print("\n--- 1. Global C stocks (p. 1-2) ---")
stock_tot, stock_tot_u = 861, 66
pools = [("soil", 383, 30, 44), ("biomass", 363, 28, 42), ("deadwood", 73, 6, 8), ("litter", 43, 3, 5)]
pool_sum = sum(x[1] for x in pools)
pool_u_quad = quad(*(x[2] for x in pools))
pool_u_lin = sum(x[2] for x in pools)
print(f"Pool sum: {pool_sum} vs reported {stock_tot} (diff={pool_sum-stock_tot:+d})")
print(f"Pool unc quad: {pool_u_quad:.2f}, linear sum: {pool_u_lin} vs reported {stock_tot_u}")
for name, val, u, rep_pct in pools:
    pct = 100 * val / stock_tot
    pct2 = 100 * val / pool_sum
    print(f"  {name:10s}: {val}±{u} -> {pct:.2f}% (of 861), {pct2:.2f}% (of 862), rep={rep_pct}%, relU={u/val:.4f}")

biomes = [("tropical", 471, 93, 55, 1949, 242), ("boreal", 272, 23, 32, 1135, 239), ("temperate", 119, 6, 13, 767, 155)]
biome_sum = sum(x[1] for x in biomes)
biome_u_quad = quad(*(x[2] for x in biomes))
biome_u_lin = sum(x[2] for x in biomes)
print(f"\nBiome sum: {biome_sum} vs reported {stock_tot} (diff={biome_sum-stock_tot:+d})")
print(f"Biome unc quad: {biome_u_quad:.2f}, linear sum: {biome_u_lin} vs reported {stock_tot_u} (!!!)")
print(f"  NOTE: Tropical unc alone is {biomes[0][2]} > total unc {stock_tot_u}!!")
for name, val, u, rep_pct, area, rep_dens in biomes:
    pct = 100 * val / stock_tot
    dens = val * 1000 / area  # Pg / Mha = 10^15 g / 10^6 ha = 10^9 g/ha = 1000 Mg/ha
    print(f"  {name:10s}: {val}±{u} -> {pct:.2f}% (rep {rep_pct}%), relU={u/val:.4f}, dens={dens:.2f} Mg C/ha (rep {rep_dens})")

# Non-biomass share of global C stock (p. 3: "60% of the global forest C stock")
non_bio_stock = 383 + 73 + 43
print(f"\nNon-biomass C stock: {non_bio_stock}/{stock_tot} = {100*non_bio_stock/stock_tot:.2f}% (text says '60%')")
print(f"  (383+73+43=499; 499/861=57.96%, 44%+8%+5%=57%)")

# 2. Forest areas
print("\n--- 2. Forest areas ---")
a_bor, a_tmp, a_ti, a_tr, a_trop = 1135, 767, 1392, 557, 1949
print(f"TI + TR = {a_ti + a_tr} vs reported tropical {a_trop}")
print(f"TI / Trop = {100*a_ti/a_trop:.2f}% (text: ~70%), TR / Trop = {100*a_tr/a_trop:.2f}% (text: ~30%)")
a_tot = a_bor + a_tmp + a_trop
print(f"Total biome area = {a_tot} Mha (text: 3.9 billion ha, representing 95% of world's forests)")
print(f"  Trop / Total = {100*a_trop/a_tot:.2f}% (text: ~50%)")
print(f"  If 3851 is 95%, world total = {a_tot/0.95:.1f} Mha -> excluded = {a_tot/0.95 - a_tot:.1f} Mha (Table 3 fn 6 says 210 Mha; Table 2 fn 9 says Alaska 51 + N.Canada 118 = 169 Mha + other wooded land)")
print(f"  Compare 3851 with Table 2 implied area in 2000-2007: 4017/1.04 = {4017/1.04:.1f} Mha; 1990-1999: 4068/1.04 = {4068/1.04:.1f} Mha")

# 3. Text percentage changes & shares vs Table 1 & Table 2
print("\n--- 3. Text percentage changes & shares vs Table 1 & Table 2 ---")
checks = [
    ("Temperate increase (T1: 0.67->0.78)", (0.78 - 0.67) / 0.67 * 100, "17%"),
    ("Temperate increase (T2: 673->777)", (777 - 673) / 673 * 100, "17%"),
    ("Tropical intact decrease (T1: 1.33->1.02)", (1.02 - 1.33) / 1.33 * 100, "-23%"),
    ("Tropical intact decrease (T2: 1328->1017)", (1017 - 1328) / 1328 * 100, "-23%"),
    ("Boreal share 90s (T2: 493/2494)", 493 / 2494 * 100, "20%"),
    ("Boreal share 00s (T2: 499/2294)", 499 / 2294 * 100, "22%"),
    ("Boreal share 90s (T1: 0.50/2.50)", 0.50 / 2.50 * 100, "20%"),
    ("Boreal share 00s (T1: 0.50/2.30)", 0.50 / 2.30 * 100, "22%"),
    ("European Russia increase (T2: 146->199)", (199 - 146) / 146 * 100, "35%"),
    ("Canada biomass change (T2: 6->-53)", (-53 - 6) / 6 * 100, "reduced by half (!!!)"),
    ("Canada total change (T2: 26->10)", (10 - 26) / 26 * 100, "(-61.5%)"),
    ("Temperate share 90s (T2: 673/2494)", 673 / 2494 * 100, "27%"),
    ("Temperate share 00s (T2: 777/2294)", 777 / 2294 * 100, "34%"),
    ("US increase (T2: 179->239)", (239 - 179) / 179 * 100, "33%"),
    ("Europe biomass increase (T2: 117->137)", (137 - 117) / 117 * 100, "+17%"),
    ("China increase (T2: 135->182)", (182 - 135) / 135 * 100, "34%"),
    ("China biomass increase (T2: 60->115)", (115 - 60) / 60 * 100, "almost doubling"),
    ("Tropical intact biomass share 90s (1167/1630)", 1167 / 1630 * 100, "two-thirds"),
    ("Tropical intact biomass share 00s (870/1444)", 870 / 1444 * 100, "two-thirds"),
    ("Tropical intact biomass avg (10*1167+8*870)/18", (10*1167 + 8*870)/18/1000, "1.0 PgC yr-1"),
    ("Established biomass avg (10*1630+8*1444)/18", (10*1630 + 8*1444)/18/1000, "1.5 PgC yr-1"),
    ("Tropical intact biomass / Est biomass (18yr)", (10*1167+8*870)/(10*1630+8*1444)*100, "two-thirds (66.7%)"),
    ("All tropics share of gross sink 90s (2903/4068)", 2903 / 4068 * 100, "~70%"),
    ("All tropics share of gross sink 00s (2740/4017)", 2740 / 4017 * 100, "~70%"),
    ("All tropics avg share (18yr)", (10*2903+8*2740)/(10*4068+8*4017)*100, "~70%"),
    ("Non-biomass share Est 90s ((2494-1630)/2494)", (2494-1630)/2494*100, "35%"),
    ("Non-biomass share Est 00s ((2294-1444)/2294)", (2294-1444)/2294*100, "35%"),
    ("Non-biomass share Est 18yr", (10*(2494-1630)+8*(2294-1444))/(10*2494+8*2294)*100, "35%"),
    ("Non-biomass share Gross 18yr", (10*(4068-2991)+8*(4017-2941))/(10*4068+8*4017)*100, "35% (Gross is 26.6%)"),
    ("Boreal deadwood share 00s (132/499)", 132 / 499 * 100, "27%"),
    ("Boreal litter share 90s (103/493)", 103 / 493 * 100, "20%"),
    ("Boreal litter share 00s (100/499)", 100 / 499 * 100, "20%"),
    ("Soil share Est 18yr", (10*286+8*230)/(10*2494+8*2294)*100, ">10%"),
    ("Soil share Gross 18yr", (10*498+8*456)/(10*4068+8*4017)*100, ">10%"),
    ("HWP share Est 90s (209/2494)", 209/2494*100, "~8%"),
    ("HWP share Est 00s (188/2294)", 188/2294*100, "~8%"),
    ("Tropical defor vs fossil 90s (3.03/6.5)", 3.03/6.5*100, "~40%"),
    ("Tropical defor vs fossil 00s (2.82/7.6)", 2.82/7.6*100, "~40%"),
    ("Tropical defor vs fossil 18yr", (10*3.03+8*2.82)/(10*6.5+8*7.6)*100, "~40%"),
]
for label, val, rep in checks:
    print(f"  {label:48s}: calc={val:7.2f} | text={rep}")

# 4. Cumulative fluxes 1990-2007 (p. 4)
print("\n--- 4. Cumulative fluxes 1990-2007 (p. 4) ---")
cum_est_t1 = 10*2.50 + 8*2.30
cum_est_t2 = (10*2494 + 8*2294)/1000
cum_gross_t1 = 10*4.07 + 8*4.02
cum_gross_t2 = (10*4068 + 8*4017)/1000
cum_ff = 10*6.5 + 8*7.6
print(f"Cumulative established: T1={cum_est_t1:.2f}, T2={cum_est_t2:.2f}, 18*2.41={18*2.41:.2f} (text: ~43 PgC)")
print(f"Cumulative gross:       T1={cum_gross_t1:.2f}, T2={cum_gross_t2:.2f}, 18*4.05={18*4.05:.2f} (text: 73 PgC)")
print(f"Cumulative fossil fuel: {cum_ff:.2f} (text: 126 PgC)")
print(f"Ratio gross/ff:         {cum_gross_t1/cum_ff*100:.2f}% (text: 60%)")

# 5. Text vs Table 1 rounding checks
print("\n--- 5. Text vs Table 1 rounding checks ---")
# Check every number quoted in prose against Table 1
print("  Global gross sink: text says '4.0 ± 0.7 PgC yr-1' (p.2) and '4.0 PgC y-1' (p.4), Table 1 1990-2007 = '4.05 ± 0.67' (4.05 rounds to 4.1 or 4.0 depending on round-half-to-even; note 10*4.068+8*4.017 = 72.816/18 = 4.0453 -> rounds to 4.0!)")
print(f"    Exact T2 weighted avg Global Gross = {(10*4068+8*4017)/18/1000:.4f} PgC yr-1 -> rounds to 4.0 (1 dp) and 4.05 (2 dp)!")
print("  Tropical intact 1990-1999: text says '1.3 ± 0.3' (p.2), Table 1 = '1.33 ± 0.35', Table 2 = '1328 ± 347' -> 0.347 rounds to 0.3 (1 dp) and 0.35 (2 dp)!")
print("  Global net 1990-1999 & 2000-2007: text says '1.0 ± 0.8 and 1.2 ± 0.9', Table 1 = '1.04 ± 0.79 and 1.20 ± 0.85' -> 0.85 rounds to 0.9!")
print("  Tropical regrowth: text says '1.6 ± 0.5 and 1.7 ± 0.5', Table 1 = '1.57 ± 0.50 and 1.72 ± 0.54' -> matches!")
print("  Tropical gross defor: text says '3.0 ± 0.5 and 2.8 ± 0.5', Table 1 = '-3.03 ± 0.49 and -2.82 ± 0.45' -> matches!")
print("  Tropical LUC: text says '1.5 ± 0.7 and 1.1 ± 0.7', Table 1 = '-1.46 ± 0.70 and -1.10 ± 0.70' -> matches!")
print("  All tropics combined: text says '2.9 ± 0.6 and 2.7 ± 0.7', Table 2 = '2903 ± 605 and 2740 ± 718' -> matches!")

# 6. Significance test of tropical intact decrease (1.33 ± 0.35 vs 1.02 ± 0.47)
z_ti = (1.02 - 1.33) / quad(0.35, 0.47)
z_tmp = (0.78 - 0.67) / quad(0.08, 0.09)
z_er = (199 - 146) / quad(37, 50)
print("\n--- 6. Two-period difference z-tests (assuming independent uncertainties) ---")
print(f"  Tropical intact: diff={1.02-1.33:+.2f} ± {quad(0.35,0.47):.3f}, z={z_ti:.2f}")
print(f"  Temperate:       diff={0.78-0.67:+.2f} ± {quad(0.08,0.09):.3f}, z={z_tmp:.2f}")
print(f"  European Russia: diff={199-146:+d} ± {quad(37,50):.2f}, z={z_er:.2f}")
