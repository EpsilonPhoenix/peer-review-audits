# Standalone check for Chapter 5 decent-living energy floors (C2).
# All numbers are hardcoded from the chapter text; no files are read.
# Sources in the chapter:
# - Executive Summary / p.517: minimum 20-50 GJ cap-1 yr-1 (Rao et al. 2019b);
#   Figure 5.3 caption calls the same 20-50 GJ range final energy use for DLS.
# - p.516: decent living energy thresholds 13 to 18.4 GJ cap-1 yr-1 of final energy.
# - p.517: final energy for DLS by 2050 estimated at 15.3 GJ cap-1 yr-1 (Millward-Hopkins);
#   Brazil/South Africa/India DLS estimates 15 to 25 GJ cap-1 yr-1 (Rao et al. 2019b).

es_minimum, es_maximum = 20.0, 50.0          # Executive Summary claim C2
millward_low, millward_high = 13.0, 18.4     # p.516 final-energy thresholds
millward_2050 = 15.3                         # p.517 final energy for DLS in 2050
rao_three_low, rao_three_high = 15.0, 25.0   # p.517 Brazil, South Africa, India

def overlap(a, b):
    return max(0.0, min(a[1], b[1]) - max(a[0], b[0]))

print(f"ES/Rao minimum range: {es_minimum:.1f}-{es_maximum:.1f} GJ cap-1 yr-1")
print(f"Millward-Hopkins final-energy thresholds: {millward_low:.1f}-{millward_high:.1f} GJ cap-1 yr-1")
print(f"Overlap ES range with Millward thresholds: {overlap((es_minimum, es_maximum), (millward_low, millward_high)):.1f} GJ")
print(f"ES minimum minus Millward threshold maximum: {es_minimum - millward_high:.1f} GJ")
print(f"Millward-Hopkins 2050 DLS final energy: {millward_2050:.1f} GJ cap-1 yr-1")
print(f"ES minimum minus 2050 DLS estimate: {es_minimum - millward_2050:.1f} GJ")
print(f"ES minimum / 2050 DLS estimate: {es_minimum / millward_2050:.4f}")
print(f"Rao three-country DLS range: {rao_three_low:.1f}-{rao_three_high:.1f} GJ cap-1 yr-1")
print(f"ES minimum minus three-country low end: {es_minimum - rao_three_low:.1f} GJ")
print(f"Overlap ES range with three-country range: {overlap((es_minimum, es_maximum), (rao_three_low, rao_three_high)):.1f} GJ")
print("Result: the ES 20-50 GJ range does not overlap the 13-18.4 GJ final-energy thresholds,")
print("and its low end lies above both the 15.3 GJ 2050 DLS estimate and the 15 GJ low end for")
print("Brazil, South Africa and India given in the same section.")
