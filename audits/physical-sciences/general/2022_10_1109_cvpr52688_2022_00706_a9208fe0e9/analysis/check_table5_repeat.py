# Protocol counts hardcoded from Section 4.1: 400 images per condition, 4 conditions, sequence repeated 10 times.
# Table 5 round 1 and round 10 cells hardcoded in Fog/Night/Rain/Snow order.
images_per_condition = 400
conditions = 4
rounds = 10
unique_images = images_per_condition * conditions
total_exposures = images_per_condition * conditions * rounds
first_exposures = unique_images
repeat_exposures = total_exposures - first_exposures
repeat_share = repeat_exposures / total_exposures

source_round = [69.1, 40.3, 59.7, 57.8]
cotta_round_1 = [70.9, 41.2, 62.4, 59.7]
cotta_round_10 = [70.8, 41.0, 62.8, 59.7]

def mean(values):
    return sum(values) / len(values)

source_mean = mean(source_round)
print("unique images:", unique_images)
print("total image exposures over 10 rounds:", total_exposures)
print("repeat exposures:", repeat_exposures)
print("repeat share:", round(repeat_share, 3))
print("Source mean:", round(source_mean, 3))
print("CoTTA round 1 mean:", round(mean(cotta_round_1), 3))
print("CoTTA round 1 minus Source:", round(mean(cotta_round_1) - source_mean, 3))
print("CoTTA round 10 mean:", round(mean(cotta_round_10), 3))
print("CoTTA round 10 minus Source:", round(mean(cotta_round_10) - source_mean, 3))
