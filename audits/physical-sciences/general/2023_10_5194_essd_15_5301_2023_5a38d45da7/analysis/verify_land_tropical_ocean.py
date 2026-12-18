# Section 3.8.2: latitudinal ocean pieces for 2013-2022, hardcoded from the paper.
# North inversion ocean 1.2, tropics inversion ocean -0.3 with range [-0.1, 0.8],
# south inversion ocean 1.5; global inversion ocean sink 3.0 (Section 3.8.1).
north, tropics, south = 1.2, -0.3, 1.5
lo, hi = -0.1, 0.8
global_inv = 3.0
regional_sum = north + tropics + south
print(f"tropical central value {tropics} lies inside its printed range [{lo}, {hi}]: {lo <= tropics <= hi}")
print(f"how far below the lower bound it sits: {lo - tropics:.1f} Gt C yr-1")
print(f"north + tropics + south = {north} + ({tropics}) + {south} = {regional_sum:.1f} Gt C yr-1")
print(f"global inversion ocean sink = {global_inv:.1f} Gt C yr-1; mismatch = {global_inv - regional_sum:.1f} Gt C yr-1")
# Rounding to one decimal places each regional value within 0.05 of the printed number,
# so the sum of the three true values lies within 0.15 of 2.4, far from 3.0.
print(f"largest regional sum compatible with one-decimal rounding: {regional_sum + 0.15:.2f} Gt C yr-1 (still below {global_inv - 0.05:.2f})")
print(f"sum with a positive tropical value of 0.3 instead: {north + 0.3 + south:.1f} Gt C yr-1, and 0.3 lies inside [{lo}, {hi}]: {lo <= 0.3 <= hi}")
