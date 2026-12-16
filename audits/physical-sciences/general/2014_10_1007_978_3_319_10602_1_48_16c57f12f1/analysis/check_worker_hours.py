# Standalone check of worker-hour figures stated in the paper.
# Instance Segmentation: segmenting 2,500,000 instances at over 22 worker hours per 1,000 segmentations.
# Category Labeling: 17,751 worker hours. Instance Spotting: 8,417 worker hours. Discussion: around 60,000 worker hours total.
instances = 2500000
rate_per_1000 = 22
category_hours = 17751
spotting_hours = 8417
stated_total = 60000

min_segmentation_hours = instances / 1000 * rate_per_1000
min_total_hours = min_segmentation_hours + category_hours + spotting_hours
max_segmentations_in_stated_total = (stated_total - category_hours - spotting_hours) / rate_per_1000 * 1000

print(f"Minimum segmentation hours for 2,500,000 instances at 22 per 1,000: {min_segmentation_hours:.0f}")
print(f"Minimum total with other two stages: {min_total_hours:.0f}")
print(f"Excess over stated around-60,000 total: {min_total_hours - stated_total:.0f}")
print(f"Maximum segmentations fitting in 60,000 after other stages: {max_segmentations_in_stated_total:.0f}")
