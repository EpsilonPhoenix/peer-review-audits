# Marginal counts from Appendix J (Table 25), n = 282 studies.
# Overlaps recounted study-by-study from the Appendix A list of 282 studies
# (technology codes per study; split Vlasova et al. row merged back together).
# Paper Section 3.3 reports: SCT+TBT 86%, SCT+MPT 81%, SCT+SNT 77%, SCT+LMS 68%
# "of all possible cases", without defining that denominator.
sct = 146
pairs = [
    ("text-based tools", 90, 77, 86),
    ("multimodal production tools", 98, 79, 81),
    ("social networking tools", 40, 31, 77),
    ("learning management systems", 117, 80, 68),
]
for name, n_other, overlap, reported in pairs:
    pct_of_sct = overlap / sct * 100
    pct_of_smaller = overlap / min(sct, n_other) * 100
    implied_if_share_of_sct = reported / 100 * sct
    print(
        f"SCT + {name}: overlap={overlap}, reported={reported}% | "
        f"share of {sct} SCT studies = {pct_of_sct:.1f}% | "
        f"share of smaller group ({min(sct, n_other)}) = {pct_of_smaller:.1f}% | "
        f"reported % as share of SCT would imply {implied_if_share_of_sct:.1f} studies, "
        f"but only {n_other} studies used {name}"
    )
