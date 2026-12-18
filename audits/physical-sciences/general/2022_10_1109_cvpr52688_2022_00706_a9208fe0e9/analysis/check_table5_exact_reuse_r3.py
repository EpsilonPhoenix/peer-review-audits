# Table 5 cells (rounds 1, 4, 7, 10; Fog/Night/Rain/Snow order) hardcoded from the paper.
source_rounds = [
    [69.1, 40.3, 59.7, 57.8],
    [69.1, 40.3, 59.7, 57.8],
    [69.1, 40.3, 59.7, 57.8],
    [69.1, 40.3, 59.7, 57.8],
]
bn_rounds = [
    [62.3, 38.0, 54.6, 53.0],
    [62.3, 38.0, 54.6, 53.0],
    [62.3, 38.0, 54.6, 53.0],
    [62.3, 38.0, 54.6, 53.0],
]
cotta_rounds = [
    [70.9, 41.2, 62.4, 59.7],
    [70.9, 41.0, 62.7, 59.7],
    [70.9, 41.0, 62.8, 59.7],
    [70.8, 41.0, 62.8, 59.7],
]
tent_rounds = [
    [69.0, 40.2, 60.1, 57.3],
    [66.5, 36.3, 58.7, 54.0],
    [64.2, 32.8, 55.3, 50.9],
    [61.8, 29.8, 51.9, 47.8],
]

def mean(row):
    return sum(row) / len(row)

def differing_cells(rounds):
    return sum(1 for row in rounds for i in range(4) if row[i] != rounds[0][i])

print("Source identical across rounds 1/4/7/10:", all(r == source_rounds[0] for r in source_rounds))
print("BN Stats Adapt identical across rounds 1/4/7/10:", all(r == bn_rounds[0] for r in bn_rounds))
print("Differing fixed-model cells (Source+BN, 32 cells):", differing_cells(source_rounds) + differing_cells(bn_rounds))
print("CoTTA mean round 1:", round(mean(cotta_rounds[0]), 3))
print("CoTTA mean round 10:", round(mean(cotta_rounds[-1]), 3))
print("CoTTA round 10 minus round 1:", round(mean(cotta_rounds[-1]) - mean(cotta_rounds[0]), 3))
print("TENT-continual mean round 1:", round(mean(tent_rounds[0]), 3))
print("TENT-continual mean round 10:", round(mean(tent_rounds[-1]), 3))
print("TENT-continual round 10 minus round 1:", round(mean(tent_rounds[-1]) - mean(tent_rounds[0]), 3))
