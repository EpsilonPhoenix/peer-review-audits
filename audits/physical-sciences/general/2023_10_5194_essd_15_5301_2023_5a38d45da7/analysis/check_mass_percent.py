mass_1750 = 590
mass_2022 = 886
mass_pct = (mass_2022 - mass_1750) / mass_1750 * 100
conc_1750 = 278
conc_2022 = 417.07
conc_pct = (conc_2022 - conc_1750) / conc_1750 * 100
print(f"mass increase: ({mass_2022}-{mass_1750})/{mass_1750}*100 = {mass_pct:.2f}%")
print(f"concentration increase: ({conc_2022}-{conc_1750})/{conc_1750}*100 = {conc_pct:.2f}%")
print("stated increase: 48%")
