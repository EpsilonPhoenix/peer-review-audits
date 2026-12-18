import math

# Pre-industrial river source, Section 2.4:
#   Jacobson et al. 2007:   0.45 +/- 0.18 GtC/yr
#   Resplandy et al. 2018:  0.78 +/- 0.41 GtC/yr
#   Paper average used:     0.61 GtC/yr (exact mean below)
#   Appendix C3.3 systematic allowance for this adjustment: 0.2 GtC/yr
jacobson = 0.45
jacobson_sigma = 0.18
resplandy = 0.78
resplandy_sigma = 0.41
river_mean = (jacobson + resplandy) / 2
river_mean_sigma_if_independent = 0.5 * math.sqrt(jacobson_sigma**2 + resplandy_sigma**2)
assigned_river_sigma = 0.2

# Anthropogenic land-to-ocean perturbation, Appendix D3 (Regnier et al. 2013):
#   increase in organic carbon export since pre-industrial times: 1.0 +/- 0.5 GtC/yr
#   increase in storage (LOAC reservoirs + open ocean combined):  0.65 +/- 0.35 GtC/yr
export_increase = 1.0
export_sigma = 0.5
storage_increase = 0.65
storage_sigma = 0.35
respired = export_increase - storage_increase
respired_sigma = math.sqrt(export_sigma**2 + storage_sigma**2)

print(f"mean of 0.45 and 0.78 = {river_mean:.3f} GtC/yr (paper uses 0.61; Figure B1 caption uses 0.615)")
print(f"sigma of that mean if the two estimates are independent = {river_mean_sigma_if_independent:.3f} GtC/yr (paper allowance: 0.2)")
print(f"export increase / pre-industrial river mean = {export_increase / river_mean:.2f}")
print(f"storage increase = {storage_increase:.2f} GtC/yr, which is {storage_increase / assigned_river_sigma:.2f} times the 0.2 GtC/yr river allowance")
print(f"export minus storage (respired / remainder) = {respired:.2f} +/- {respired_sigma:.2f} GtC/yr")
print(f"storage increase exceeds the paper's 0.3 GtC/yr major-uncertainty threshold: {storage_increase > 0.3}")
