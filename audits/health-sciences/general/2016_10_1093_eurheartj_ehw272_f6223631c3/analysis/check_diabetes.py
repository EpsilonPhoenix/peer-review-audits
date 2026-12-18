# Guideline Section 6.1.3 (statin adverse effects) states, for the
# Sattar et al. meta-analysis of 91,140 subjects:
#   relative risk increased by 9%, absolute risk increased by 0.2%,
#   number needed to cause one case of diabetes = 255 over 4 years.
paper_relative_increase_pct = 9.0
paper_absolute_increase_pct = 0.2
paper_nnh = 255

implied_nnh_from_absolute = 100 / paper_absolute_increase_pct
implied_absolute_from_nnh_pct = 100 / paper_nnh
ratio = implied_nnh_from_absolute / paper_nnh

# Control risks implied by each version if treated risk = 1.09 x control risk
control_from_absolute = paper_absolute_increase_pct / (paper_relative_increase_pct / 100)
control_from_nnh = implied_absolute_from_nnh_pct / (paper_relative_increase_pct / 100)

print(f"Paper absolute increase: {paper_absolute_increase_pct}%")
print(f"NNH implied by 0.2% absolute increase: {implied_nnh_from_absolute:.0f}")
print(f"Paper NNH: {paper_nnh}")
print(f"Absolute increase implied by NNH {paper_nnh}: {implied_absolute_from_nnh_pct:.3f}%")
print(f"Implied NNH (500) divided by paper NNH (255): {ratio:.2f}")
print(f"Control risk implied by 0.2% + RR 1.09: {control_from_absolute:.2f}%")
print(f"Control risk implied by NNH 255 + RR 1.09: {control_from_nnh:.2f}%")
print(f"Internal inconsistency factor: {implied_absolute_from_nnh_pct / paper_absolute_increase_pct:.2f}x")
