# Standalone GRIM / denominator test for Results section (N = 24 included studies)
# Percentages quoted verbatim from Results (sec:sec7), Santos et al. (2018), Rev Lat Am Enfermagem 26:e3069
n_reported = 24
cases = [
    ("Published last 3 years", 80),
    ("Year 2015", 40),
    ("Year 2016", 28),
    ("Year 2017", 12),
    ("Language: English", 36),
    ("Language: Spanish", 28),
    ("Language: Portuguese", 36),
    ("Design: Quantitative", 32),
    ("Design: Qualitative", 32),
    ("Design: Narrative-discursive", 36),
    ("Area: Health Sciences", 75),
    ("Area: Physicians", 53),
    ("Area: Nurses", 14),
    ("Area: Obstetrician nurses", 8),
    ("Area: Social Sci & Hum", 25),
    ("Area: Lawyers", 8),
    ("Area: Anthropologists", 17),
    ("Region: Latin America", 75),
    ("Region: Europe", 4.2),
    ("Region: Africa", 8.3),
    ("Region: North America", 12.5),
    ("Evidence: Level VI", 62.5),
    ("Evidence: Level VII", 37.5),
]
print(f"Testing reported percentages against N={n_reported} (and checking N=25):")
for label, pct in cases:
    c24 = n_reported * pct / 100.0
    ok24 = abs(c24 - round(c24)) <= 0.12  # max half-step for 1-decimal pct or integer rounding
    int_ok24 = round(100.0 * round(c24) / 24) == pct or round(100.0 * round(c24) / 24, 1) == pct
    c25 = 25 * pct / 100.0
    int_ok25 = round(100.0 * round(c25) / 25) == pct or round(100.0 * round(c25) / 25, 1) == pct
    status = "OK(24)" if int_ok24 else ("GRIM_FAIL(N=24; EXACT_FOR_N=25)" if int_ok25 else "GRIM_FAIL(N=24)")
    print(f"  {label:28s}: {pct:5.1f}% | 24*p={c24:5.2f} (nearest int {round(c24):2d} -> {100*round(c24)/24:5.2f}%) | 25*p={c25:5.2f} | {status}")
