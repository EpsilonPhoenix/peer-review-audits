# Paper simulation constants: 5,000 anchor points in a circle of radius 3 centred at (10,10),
# described only as uniformly scattered/chosen (no sampling formula or seed is reported),
# run to T=200 with learning rates 0.1 / 0.01 / 0.001 and results shown as figures.
radius = 3.0
mean_radius_if_uniform_in_radius = radius / 2      # density constant in r on [0, radius]
mean_radius_if_uniform_in_area = 2 * radius / 3    # density proportional to r (equal area)
print(f"circle radius={radius:.1f}")
print(f"mean centre distance, uniform-in-radius reading: {mean_radius_if_uniform_in_radius:.2f}")
print(f"mean centre distance, uniform-in-area reading:    {mean_radius_if_uniform_in_area:.2f}")
print(f"difference in mean distance: {mean_radius_if_uniform_in_area-mean_radius_if_uniform_in_radius:.2f}")
print(f"learning-rate schedule drops: 0.1 -> 0.01 -> 0.001")
print(f"(2-IoU) step multiplier ranges from {2-1.0:.1f} (IoU=1) to {2-0.0:.1f} (IoU=0)")
print(f"case-count check: 7 x 7 x 7 x 5000 = {7*7*7*5000}")
