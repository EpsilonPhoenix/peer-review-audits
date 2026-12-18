# Standalone check for Figure 5.6 well-being scoring (C3).
# All inputs are hardcoded from Figure 5.6 (p.523) as printed in the chapter; no files are read.
# Each entry is one non-blank cell of the figure, transcribed in row order,
# e.g. "[+2/-1]" is a cell containing both a positive and a negative score.
DIMENSIONS = ["Food","Water","Air","Health","Sanitation","Energy","Shelter","Mobility","Education","Communication","Social protection","Participation","Personal Security","Social cohesion","Political stability","Economic stability","Material provision"]
STRATEGIES = [
    'Sufficiency (adequate floor space, etc.)',
    'Efficiency',
    'Lower carbon and renewable energy',
    'Food waste',
    'Over-consumption',
    'Plant based diets',
    'Teleworking and online education system',
    'Non-motorised transport',
    'Shared mobility',
    'Electric vehicles (EVs)',
    'Compact city',
    'Circular and shared economy',
    'Systems approach in urban policy and practice',
    'Nature-Based Solutions',
    'Using less material by design',
    'Product life extension',
    'Energy efficiency',
    'Circular economy',
]
ROWS = [
    '[+1] [+2] [+2] [+3] [+1] [+3] [+1] [+1] [+1] [+2] [+1] [+1] [+2] [+2] [+2]',
    '[+2] [+2] [+3/–1] [+3/–1] [+1] [+3] [+2] [+1] [+1] [+1] [+1] [+2/–1] [+2] [+2/–1]',
    '[+2/–1] [+2/–1] [+3] [+3] [+3] [+1] [+1] [+1] [+2] [+1] [+1] [+2/–1] [+2/–1] [+2]',
    '[+1] [+2] [+2] [+2] [+1] [+1] [+1] [–1/+1] [+1] [+1] [+1]',
    '[+1] [+1/–1] [+1/–1] [+3] [+1/–1] [+2] [+1]',
    '[+2] [+2] [+3] [+3] [–1] [+3] [+1] [–1] [+2]',
    '[+1] [+3] [+2] [+2] [+1] [+2] [–1] [+2] [+1] [+2] [+1/–1] [+2] [+2] [+2]',
    '[+2] [+1] [+1] [+3] [+2] [+3] [+1] [+3] [+1] [+1] [+2] [+2] [+2] [+2]',
    '[+1] [+3] [+2] [+1] [+2] [+1] [+2] [+1] [+1/–1] [+1/–1] [–1] [+2] [+2]',
    '[+1] [+2] [+1] [+1] [+3] [+2] [+3] [+2] [+2] [–1]',
    '[+2/–1] [+1] [+2/–1] [+3/–1] [+1] [+3/–1] [–1] [+3] [+1] [+1/–1] [+2] [+1] [+1] [+1/–1] [+1] [+1]',
    '[+2] [+1] [+2] [+2] [+3] [+2/–1] [+3] [+1] [+1] [+1] [+1] [+2] [+1] [+1] [+2] [+3]',
    '[+1] [+2] [+2] [+3] [+1] [+3] [+2] [+3] [+1] [–1] [+1] [+2] [+1] [+1] [+3]',
    '[+2] [+1/–1] [+3/–1] [+3] [+1] [+3] [+1/–1] [+1] [+2] [+2] [+3] [+1] [+2/–2] [+3] [+1]',
    '[+2] [+2] [+3] [+2] [+2] [+3] [+2] [+2] [+1] [+2] [+1] [+1] [+1] [+1] [+1] [+2] [+3]',
    '[+2] [+2] [+3] [+2] [+2] [+3] [+2] [+2] [+1] [+2] [+1] [–1] [+1] [+1] [+1] [+2] [+3]',
    '[+2] [+2] [+3] [+1] [+2] [+3] [+2] [+2] [+1] [+2] [+2] [+2] [+1] [+1] [+2] [+2]',
    '[+2] [+2] [+3] [+1] [+2] [+3] [+2] [+2] [+1] [+2] [+1] [+1] [+2] [+1] [+2] [+3]',
]

import re

def scores(cell):
    return [int(x) for x in re.findall(r"[+-]?\d+", cell.replace(chr(8211), "-"))]

n_strategies = len(STRATEGIES)
n_dimensions = len(DIMENSIONS)
total_cells = n_strategies * n_dimensions
claimed_cells = 19 * 18

pure_positive = pure_negative = mixed = 0
positive_entries = negative_entries = 0
positive_score = negative_score = 0
nonblank = 0
for row in ROWS:
    for cell in row.split():
        nonblank += 1
        vals = scores(cell)
        has_pos = any(v > 0 for v in vals)
        has_neg = any(v < 0 for v in vals)
        if has_pos and has_neg:
            mixed += 1
        elif has_pos:
            pure_positive += 1
        elif has_neg:
            pure_negative += 1
        for v in vals:
            if v > 0:
                positive_entries += 1
                positive_score += v
            else:
                negative_entries += 1
                negative_score += -v

blank = total_cells - nonblank
any_positive_cells = pure_positive + mixed
any_negative_cells = pure_negative + mixed

print(f"Printed Figure 5.6 strategies: {n_strategies}")
print(f"Printed Figure 5.6 dimensions: {n_dimensions}")
print(f"Printed Figure 5.6 cells (strategies x dimensions): {total_cells}")
print(f"Claimed in text: 19 x 18 = {claimed_cells} cells; difference: {claimed_cells - total_cells}")
print(f"Non-blank cells: {nonblank}")
print(f"Pure positive cells: {pure_positive} ({pure_positive / total_cells:.2%})")
print(f"Pure negative cells: {pure_negative} ({pure_negative / total_cells:.2%})")
print(f"Mixed positive/negative cells: {mixed} ({mixed / total_cells:.2%})")
print(f"Blank/no-impact cells: {blank} ({blank / total_cells:.2%})")
print(f"Cells with any positive score: {any_positive_cells} ({any_positive_cells / total_cells:.2%})")
print(f"Cells with any negative score: {any_negative_cells} ({any_negative_cells / total_cells:.2%})")
print(f"Positive score entries: {positive_entries}")
print(f"Negative score entries: {negative_entries}")
print(f"Entry ratio positive/negative: {positive_entries / negative_entries:.4f}")
print(f"Positive score sum: {positive_score}")
print(f"Negative score magnitude sum: {negative_score}")
print(f"Score-weighted ratio positive/negative: {positive_score / negative_score:.4f}")
print(f"Chapter text percentages 79% positive and 3% negative give ratio: {79 / 3:.4f}")
print("Result: no natural counting of the printed figure gives a factor of 11;")
print("cells with a negative score are 11.11% of the figure, not 3%, because mixed")
print("cells contain negative scores as well as positive ones.")
