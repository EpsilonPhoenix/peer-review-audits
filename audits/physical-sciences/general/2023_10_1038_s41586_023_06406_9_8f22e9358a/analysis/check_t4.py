# Ticket 4 check: Chilika Lagoon single-case attribution (Claims C4 illustration / p.2 and p.8).
# Hardcoded timeline from the paper itself:
# - Ramsar designation 1981; Montreux Record listing 1993; delisted 2001.
# - Degradation causes named in the same paragraph: aquaculture, development infrastructure.
# - The paper presents no comparison wetland, no control, and no quantified before/after
#   ecological series in that paragraph (indicators named without values).

ramsar = 1981
montreux = 1993
delisted = 2001

comparison_wetlands = 0
quantified_outcome_values_in_paragraph = 0
concurrent_causes_named = ["aquaculture", "development infrastructure", "extractive-activity focus", "strict-conservation focus"]

print(f"1981 Ramsar -> 1993 Montreux Record: {montreux-ramsar} years")
print(f"1993 Montreux Record -> 2001 delisting: {delisted-montreux} years")
print(f"Total span compressed into one before/after story: {delisted-ramsar} years")
print(f"Concurrent causes/interventions named in the same account: {len(concurrent_causes_named)} ({', '.join(concurrent_causes_named)})")
print(f"Comparison wetlands analysed: {comparison_wetlands}")
print(f"Quantified before/after outcome values reported in paragraph: {quantified_outcome_values_in_paragraph}")
print("Result: one wetland over 20 years with several concurrent causes and no comparison cannot isolate a plural-values shift as the cause of delisting/recovery.")
