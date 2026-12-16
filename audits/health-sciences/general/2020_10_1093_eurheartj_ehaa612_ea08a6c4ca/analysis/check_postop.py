# Section 11.19.2 in the paper: "37% higher risk of long-term stroke"
# with ">1-year stroke rates were 2.4% vs. 0.4%, respectively"
# Numbers below are hardcoded from that sentence.
with_postop_af = 2.4
without_postop_af = 0.4
stated_percent_higher = 37

risk_ratio = with_postop_af / without_postop_af
percent_higher = (with_postop_af - without_postop_af) / without_postop_af * 100
absolute_difference = with_postop_af - without_postop_af
rate_implied_by_stated_percent = without_postop_af * (1 + stated_percent_higher / 100)

print(f"rate with postoperative AF: {with_postop_af}%")
print(f"rate without postoperative AF: {without_postop_af}%")
print(f"risk ratio from the two rates: {risk_ratio:.2f}")
print(f"percent higher implied by the two rates: {percent_higher:.1f}%")
print(f"absolute difference from the two rates: {absolute_difference:.1f} percentage points")
print(f"stated percent higher: {stated_percent_higher}%")
print(f"rate with postoperative AF implied by a {stated_percent_higher}% increase on 0.4%: {rate_implied_by_stated_percent:.2f}%")
print("the stated 37% increase and the 2.4% vs 0.4% rates do not describe the same increase")
