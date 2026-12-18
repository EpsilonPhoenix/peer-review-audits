# Hardcoded from Section 4.3 / Table 1 and Section 5 Discussion of Jin et al.
total_universities = 40
proactive_any_observability = 7   # Section 4.3: seven universities, any of the three observability themes
continuous_evaluation = 5          # Table 1 / Section 4.3: Continuous Evaluation N=5
collaboration = 4
ongoing_monitoring = 3
print(f"Any observability theme (Section 4.3): {proactive_any_observability}/{total_universities} = {100*proactive_any_observability/total_universities:.1f}%")
print(f"Continuous Evaluation only (Table 1): {continuous_evaluation}/{total_universities} = {100*continuous_evaluation/total_universities:.1f}%")
print(f"Discussion calls n=7 'actively engaging in evaluation measures'; excess over Continuous Evaluation = {proactive_any_observability-continuous_evaluation} universities")
print(f"Relative overstatement: {100*(proactive_any_observability-continuous_evaluation)/continuous_evaluation:.1f}%")
print(f"Sub-theme assignments 5+4+3={continuous_evaluation+collaboration+ongoing_monitoring} (overlap makes a union of 7 arithmetically possible, range 5 to 12)")
