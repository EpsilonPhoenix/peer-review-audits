# Self-contained verification of Table 3 catchment counts (p. 11) and Table 2 gauge counts
zone_counts = {"Tropical (A)": 289, "Dry (B)": 384, "Temperate (C)": 3491, "Cold (D)": 4041, "Polar (E)": 14}
all_reported = 8220
zone_sum = sum(zone_counts.values())
print(f"Table 3 zone sum: {zone_sum} vs reported All: {all_reported} (diff={zone_sum - all_reported})")
t2_low_lat, t2_high_lat, t2_total = 51271, 24815, 76086
print(f"Table 2 gauge sum: {t2_low_lat} + {t2_high_lat} = {t2_low_lat + t2_high_lat} vs total {t2_total}")
assert zone_sum == 8219 and all_reported == 8220
assert t2_low_lat + t2_high_lat == t2_total
print("CONFIRMED: Table 3 sums to 8219 (off by 1 from 8220); Table 2 split matches 76086 exactly.")
