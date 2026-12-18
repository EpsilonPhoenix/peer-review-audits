# Standalone check of the Figure 5 significance-range sentence in Section 6.2.
# Band crossings read from the plotted bands in Figure 5 (dark = point-wise,
# light = uniform, per the Figure 5 notes): the dark band's lower edge crosses
# zero at doses 0.048 and 0.882; the light band's lower edge crosses zero at
# doses 0.101 and 0.782. Cumulative shares of treated hospitals at those
# thresholds, read from the dose histogram plotted in Figure 5 (density in
# Figure 7 gives the same values to within 0.002):
cdf = {0.048: 0.0105, 0.05: 0.0109, 0.101: 0.0287, 0.78: 0.9940, 0.782: 0.9942, 0.882: 0.9990}
stated_range_share = cdf[0.78] - cdf[0.05]
uniform_range_share = cdf[0.782] - cdf[0.101]
pointwise_range_share = cdf[0.882] - cdf[0.048]
print(f"share of treated hospitals in stated range 0.05 to 0.78 = {stated_range_share:.4f}")
print(f"share in uniform-band range 0.101 to 0.782 = {uniform_range_share:.4f}")
print(f"share in point-wise range 0.048 to 0.882 = {pointwise_range_share:.4f}")
print("point-wise endpoints = 0.048 and 0.882; uniform endpoints = 0.101 and 0.782")
