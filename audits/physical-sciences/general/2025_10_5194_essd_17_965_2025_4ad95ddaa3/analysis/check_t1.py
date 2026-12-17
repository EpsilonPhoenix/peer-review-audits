from fractions import Fraction
import math

# --- 1850-2023 (Table 8 amounts, rounded to nearest 5 GtC; Sect. 3.9.1) ---
total_1850 = 710.0   # printed total emissions, GtC
land_1850 = 220.0    # printed cumulative land sink, GtC
atm_1850 = 285.0
ocean_1850 = 185.0
print("1850-2023 shares from printed amounts (%): "
      f"atmosphere={100*atm_1850/total_1850:.2f}, ocean={100*ocean_1850/total_1850:.2f}, "
      f"land={100*land_1850/total_1850:.2f}")
# Nearest-5 rounding ranges: land in [217.5,222.5), total in [707.5,712.5)
land_max_pct = 100 * 222.5 / 707.5
print(f"1850-2023 maximum possible land share under nearest-5 rounding = {land_max_pct:.4f}%")
print("A share must be >= 31.5% to round to 32%; maximum possible is below 31.5%, "
      "so the printed 32% cannot come from the printed amounts (220/710 = 31.0%).")

# --- 1960-2023 (Table 8 amounts, rounded to nearest 5 GtC; Sect. 3.9.1) ---
total_1960 = 500.0
atm_1960 = 220.0
ocean_1960 = 130.0
land_1960 = 150.0
print("1960-2023 shares from printed amounts (%): "
      f"atmosphere={100*atm_1960/total_1960:.2f}, ocean={100*ocean_1960/total_1960:.2f}, "
      f"land={100*land_1960/total_1960:.2f}")
# Atmosphere rounds to 45%  =>  A/T >= 44.5% = 89/200, with A <= 222.5
# Ocean rounds to 25%       =>  O/T <  25.5% = 51/200, with O >= 127.5
max_T_for_atm45 = Fraction(445, 2) / Fraction(89, 200)   # 222.5 / 0.445
min_T_for_ocean25 = Fraction(255, 2) / Fraction(51, 200) # 127.5 / 0.255 (strictly greater than this)
print(f"Atmosphere 45% requires total <= {float(max_T_for_atm45):.1f} GtC")
print(f"Ocean 25% requires total > {float(min_T_for_ocean25):.1f} GtC")
print("These contradict each other; at total = 500 GtC the shares are exactly 44.5% and 25.5%, "
      "which round to 45% and 26% (not 25%).")
# Brute-force confirmation on a fine grid over the nearest-5 ranges (half-up rounding)
def rhu(x):
    return math.floor(x + 0.5)
solutions = 0
A = 217.5
while A < 222.5:
    O = 127.5
    while O < 132.5:
        T = 497.5
        while T < 502.5:
            if rhu(100*A/T) == 45 and rhu(100*O/T) == 25:
                solutions += 1
            T += 0.25
        O += 0.25
    A += 0.25
print(f"Grid triples (0.25 GtC steps) satisfying BOTH 45% atmosphere and 25% ocean: {solutions}")
