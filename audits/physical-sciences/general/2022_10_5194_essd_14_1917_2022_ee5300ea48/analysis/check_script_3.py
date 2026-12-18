import math

# Total ocean area used in the text (Appendix C3.1, ETOPO1): 361.9 x 10^6 km2
etopo_ocean = 361.9e6

# Table A2 ocean areas (labelled km2):
#   CNRM total: 3.6270E+14, north 6.3971E+13, tropics 1.9025E+14, south 1.0848E+14
#   IPSL total (same 1-degree NEMO grid family): 3.6270E+08
cnrm_total = 3.6270e14
ipsl_total = 3.6270e8

#   PlankTOM12: total 3.6080E+08, north 6.2646E+07, tropics 1.1051E+08, south 1.8766E+08
plank_north = 6.2646e7
plank_tropics = 1.1051e8
plank_south = 1.8766e8

#   Other GOBMs with regional areas in Table A2 (tropics, south):
#   MPIOM-HAMOCC6: 1.9248E+08, 1.0986E+08
#   MICOM-HAMOCC:  1.9037E+08, 1.0765E+08
#   CNRM (values divided by 10^6): 1.9025E+08, 1.0848E+08
other_tropics = [1.9248e8, 1.9037e8, 1.9025e8]
other_south = [1.0986e8, 1.0765e8, 1.0848e8]

# Earth surface south of 30S: spherical cap from -90 to -30 degrees.
# Area = 2*pi*R^2 * (sin(-30deg) - sin(-90deg)) in magnitude, R = 6371 km.
R = 6371.0
south_cap_total_surface = abs(2 * math.pi * R**2 * (math.sin(math.radians(-30)) - math.sin(math.radians(-90))))

print(f"CNRM total / ETOPO ocean area = {cnrm_total / etopo_ocean:.0f}")
print(f"CNRM total / IPSL total = {cnrm_total / ipsl_total:.0f} (10^6 = km2 to m2 conversion)")
print(f"CNRM regional sum = {6.3971e13 + 1.9025e14 + 1.0848e14:.4e} (matches its own total in m2, not km2)")
print(f"PlankTOM north+tropics+south = {plank_north + plank_tropics + plank_south:.4e} km2 (matches its total 3.6080E+08, so the partition sums but is misallocated)")
print(f"Earth surface south of 30S = {south_cap_total_surface:.4e} km2")
print(f"PlankTOM south / Earth surface south of 30S = {plank_south / south_cap_total_surface:.2f} (cannot exceed 1.0)")
print(f"other GOBMs tropics range = {min(other_tropics):.4e} to {max(other_tropics):.4e} km2; PlankTOM tropics = {plank_tropics:.4e}")
print(f"other GOBMs south range = {min(other_south):.4e} to {max(other_south):.4e} km2; PlankTOM south = {plank_south:.4e}")
