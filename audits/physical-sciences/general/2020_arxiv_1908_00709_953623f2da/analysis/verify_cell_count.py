import math

# Values quoted in the Cell-based Search Space subsection: M=5, L=10, B=3.
M, L, B = 5, 10, 3

paper_entire = M**L * 2**(L*(L-1)//2)
paper_cell = (M**B * math.factorial(B+2))**4

# Block description: block k (k=1..B) has k+1 candidate inputs
# (2 from previous cells + (k-1) previous blocks), for each of I1 and I2;
# M choices for each of O1 and O2; 2 combine choices (addition/concatenation).
per_cell = 1
for k in range(1, B + 1):
    per_cell *= (k + 1)**2 * M**2 * 2
cell_total_from_description = per_cell**2  # normal and reduction cells independently

print(f"paper_entire = {paper_entire} ({paper_entire:.3e})")
print(f"paper_cell = {paper_cell} ({paper_cell:.3e})")
print(f"per_cell_from_block_description = {per_cell}")
print(f"cell_total_from_block_description = {cell_total_from_description} ({cell_total_from_description:.3e})")
print(f"paper_cell_ratio_to_recount = {paper_cell / cell_total_from_description}")
print(f"entire_ratio_to_recount = {paper_entire / cell_total_from_description:.1f}")
