import math

efos_unc = 0.5
eluc_unc = 0.7
quadrature = math.sqrt(efos_unc**2 + eluc_unc**2)
factor = 3.664
abstract_gt_c_unc = 0.8
abstract_co2_unc = 3.2
print(f"quadrature sqrt(0.5^2+0.7^2) = {quadrature:.4f} -> rounds to 0.9 Gt C")
print(f"abstract 0.8 Gt C x 3.664 = {abstract_gt_c_unc * factor:.3f} Gt CO2, not 3.2")
print(f"abstract 3.2 Gt CO2 / 3.664 = {abstract_co2_unc / factor:.4f} Gt C -> rounds to 0.9 Gt C")
print("Table 7 total uncertainty for 2022: 0.9 Gt C")
