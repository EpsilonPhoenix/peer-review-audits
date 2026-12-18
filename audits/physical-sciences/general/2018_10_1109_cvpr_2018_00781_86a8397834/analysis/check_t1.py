import math
# Numbers hardcoded from Appendix B / Section 5.1 of the paper.
# 500-iteration variances, in semantic / instance / depth order:
var_500 = {"semantic": 0.60, "instance": 62.5, "depth": 13.5}
# Final variances listed immediately afterwards (same order in the text):
var_final = {"semantic": 0.075, "instance": 3.25, "depth": 20.4}

def ratio_to_depth(var):
    w = {k: 1.0 / v for k, v in var.items()}
    return {k: w[k] / w["depth"] for k in w}

r500 = ratio_to_depth(var_500)
print("500-iter inverse-variance ratio (semantic:instance:depth):", {k: round(v, 4) for k, v in r500.items()})
print("Paper 500-iter claim: 23 : 0.22 : 1")
rf = ratio_to_depth(var_final)
print("Final inverse-variance ratio under stated order (semantic:instance:depth):", {k: round(v, 4) for k, v in rf.items()})
print("Paper final claim (semantic:instance:depth): 43 : 0.16 : 1")
print("Semantic/depth from final variances:", 20.4 / 0.075)
print("Instance/depth from final variances:", 20.4 / 3.25)
# What assignment would reproduce the claimed final ratio?
var_swapped = {"semantic": 0.075, "instance": 20.4, "depth": 3.25}
rsw = ratio_to_depth(var_swapped)
print("Ratio if instance and depth final variances are swapped:", {k: round(v, 4) for k, v in rsw.items()})
print("Discrepancy factor for instance/depth weight:", rf["instance"] / 0.16)
