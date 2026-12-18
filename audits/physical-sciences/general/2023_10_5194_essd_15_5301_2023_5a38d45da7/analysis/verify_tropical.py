import math

# Section 3.8.2, Tropics: inversion ocean flux quoted as -0.3 [-0.1, 0.8] Gt C yr-1
central, lo, hi = -0.3, -0.1, 0.8
print(f"central value {central} lies inside [{lo}, {hi}]: {lo <= central <= hi}")
print(f"lower bound minus central value = {lo - central:.1f} Gt C yr-1 (central value below its own range)")

# Latitudinal inversion ocean components in Section 3.8.2 vs global value in Table 6 / Section 3.8.1
north, tropics, south = 1.2, -0.3, 1.5
global_inv = 3.0
regional_sum = north + tropics + south
print(f"north + tropics + south = {north} + ({tropics}) + {south} = {regional_sum:.1f} Gt C yr-1")
print(f"global inversion ocean sink quoted elsewhere = {global_inv:.1f} Gt C yr-1")
print(f"absolute mismatch = {abs(global_inv - regional_sum):.1f} Gt C yr-1 (Figure 13 caption allows < 0.05)")
print(f"sum if the tropical sign were +0.3 instead of -0.3: {north + 0.3 + south:.1f} Gt C yr-1")
