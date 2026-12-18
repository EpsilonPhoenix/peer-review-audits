# Values hardcoded from Table 5 in Section 4.5 (rounds 1, 4, 7, 10; Fog/Night/Rain/Snow order).
bn_rounds = [
    [62.3, 38.0, 54.6, 53.0],
    [62.3, 38.0, 54.6, 53.0],
    [62.3, 38.0, 54.6, 53.0],
    [62.3, 38.0, 54.6, 53.0],
]
tent_rounds = [
    [69.0, 40.2, 60.1, 57.3],
    [66.5, 36.3, 58.7, 54.0],
    [64.2, 32.8, 55.3, 50.9],
    [61.8, 29.8, 51.9, 47.8],
]

def row_mean(values):
    return sum(values) / len(values)

bn_means = [row_mean(row) for row in bn_rounds]
tent_means = [row_mean(row) for row in tent_rounds]
bn_condition_changes = [bn_rounds[-1][i] - bn_rounds[0][i] for i in range(4)]
tent_condition_changes = [tent_rounds[-1][i] - tent_rounds[0][i] for i in range(4)]

print("BN Stats Adapt per-round means:", [round(x, 3) for x in bn_means])
print("BN Stats Adapt round 10 minus round 1, by condition:", [round(x, 3) for x in bn_condition_changes])
print("BN Stats Adapt mean change round 10 minus round 1:", round(bn_means[-1] - bn_means[0], 3))
print("TENT-continual per-round means:", [round(x, 3) for x in tent_means])
print("TENT-continual round 10 minus round 1, by condition:", [round(x, 3) for x in tent_condition_changes])
print("TENT-continual mean change round 10 minus round 1:", round(tent_means[-1] - tent_means[0], 3))
