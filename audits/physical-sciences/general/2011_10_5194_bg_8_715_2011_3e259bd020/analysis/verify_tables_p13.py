# Paper: 10.5194/bg-8-715-2011 (Pan et al., 2011), Tables 2, 3, 4 (Northeast US)
# Aspen-birch column (col 1) across age classes
ages = ["0-5","6-15","16-25","26-35","36-45","46-55","56-65","66-75","76-85","86-95","96-105","106-115","116-125",">125"]
t2_ab = [6919, 22281, 36838, 42019, 61769, 55281, 64006, 51475, 34200, 18388, 6781, 9200, 3719, 3550]
t3_ab = [13423, 46790, 79939, 88660, 118597, 100611, 110090, 849334, 54378, 28318, 10375, 14076, 5690, 5432]
t4_ab = [-1661, 19162, 52678, 65970, 90800, 81263, 93449, 75668, 50616, 27214, 10172, 13892, 5653, 5396]

print(f"T2 Aspen-birch sum: {sum(t2_ab):,} (reported Total: 416,426)")
print(f"T3 Aspen-birch sum: {sum(t3_ab):,} (reported Total: 1,525,713)")
print(f"T4 Aspen-birch sum: {sum(t4_ab):,} (reported Total: 590,272)")
print("Age      | T3/T2 (Mg/ha/yr) | T4/T2 (Mg/ha/yr) | (T3-T4)/T2")
for a, a2, a3, a4 in zip(ages, t2_ab, t3_ab, t4_ab):
    if a in ("46-55", "56-65", "66-75", "76-85", "86-95"):
        print(f"{a:8s} | {a3/a2:16.2f} | {a4/a2:16.2f} | {(a3-a4)/a2:10.2f}")
print(f"True 51,475 * 1.65 = {51475*1.65:,.2f} (vs reported 849,334; excess = {849334 - 84934:,} Mg C/yr)")
corrected_ab_tot = sum(t3_ab) - 849334 + 84934
corrected_reg = 76005763 - 849334 + 84934
print(f"Corrected T3 Aspen-birch Total: {corrected_ab_tot:,} (inflation: {sum(t3_ab)/corrected_ab_tot:.2f}x)")
print(f"Corrected T3 Regional Total: {corrected_reg:,} Mg C/yr (reported 76,005,763; diff = +764,400)")
