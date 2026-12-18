# Cumulative partitioning 1960-2020, Table 8 (GtC):
#   total anthropogenic emissions 455, GATM 205, SOCEAN 115, SLAND 135
#   (205 + 115 + 135 = 455, cumulative budget imbalance = 0)
total_1960_2020 = 455.0
gatm_cum = 205.0
ocean_cum = 115.0
land_cum = 135.0

# Decadal means 1960s..2011-2020, Table 6: total emissions, then SOCEAN
decadal_totals = [4.6, 5.9, 6.7, 7.7, 9.0, 10.6]
decadal_ocean = [1.1, 1.3, 1.8, 2.0, 2.2, 2.8]
decadal_gatm = [1.7, 2.8, 3.4, 3.1, 4.0, 5.1]
decadal_land = [1.2, 2.0, 1.8, 2.3, 2.6, 3.1]

# Figure 8 caption long-term averages for 1959-2020: airborne 44%, land 28%, ocean 24%
caption = {"air": 44.0, "land": 28.0, "ocean": 24.0}
caption_sum = sum(caption.values())

ocean_cumulative_pct = 100 * ocean_cum / total_1960_2020
air_cumulative_pct = 100 * gatm_cum / total_1960_2020
land_cumulative_pct = 100 * land_cum / total_1960_2020

def mean_ratio(num, den):
    return 100 * sum(n / d for n, d in zip(num, den)) / len(den)

ocean_decadal_pct = mean_ratio(decadal_ocean, decadal_totals)
air_decadal_pct = mean_ratio(decadal_gatm, decadal_totals)
land_decadal_pct = mean_ratio(decadal_land, decadal_totals)

print(f"cumulative ocean share 1960-2020 = 115/455 = {ocean_cumulative_pct:.2f}%")
print(f"cumulative air share = 205/455 = {air_cumulative_pct:.2f}%, land share = 135/455 = {land_cumulative_pct:.2f}%, sum = {air_cumulative_pct + ocean_cumulative_pct + land_cumulative_pct:.2f}%")
print(f"mean of decadal ocean ratios (Table 6) = {ocean_decadal_pct:.2f}%")
print(f"mean of decadal air ratios = {air_decadal_pct:.2f}%, land ratios = {land_decadal_pct:.2f}%")
print(f"Figure 8 caption values: air 44%, land 28%, ocean 24%, sum = {caption_sum:.0f}%")
print(f"caption ocean minus cumulative ocean = {caption['ocean'] - ocean_cumulative_pct:.2f} percentage points")
print(f"caption ocean minus decadal-mean ocean = {caption['ocean'] - ocean_decadal_pct:.2f} percentage points")
