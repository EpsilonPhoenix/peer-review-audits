# Standalone check of Table 3 (Split CIFAR-100, 10 seeds, mean +- s.e.m.).
# Numbers hardcoded from Table 3. No file reads.
scenarios = ["Task-IL", "Domain-IL", "Class-IL"]
table3 = {
    "None": [61.43, 18.42, 7.71],
    "Joint": [78.78, 46.85, 49.78],
    "Separate Networks": [76.83, None, None],
    "XdG": [69.86, None, None],
    "EWC": [76.34, 21.65, 8.24],
    "SI": [74.84, 22.58, 8.10],
    "LwF": [78.59, 29.45, 25.57],
    "DGR": [71.40, 20.52, 9.67],
    "BI-R": [79.14, 30.26, 25.81],
    "ER": [76.43, 39.00, 37.57],
    "A-GEM": [73.30, 20.51, 20.38],
    "Generative Classifier": [None, None, 46.83],
    "iCaRL": [None, None, 37.83],
}
for i, sc in enumerate(scenarios):
    ranked = sorted(
        ((v[i], k) for k, v in table3.items() if v[i] is not None), reverse=True
    )
    rank = [k for _, k in ranked].index("DGR") + 1
    best_method = max(v[i] for k, v in table3.items()
                      if k not in ("None", "Joint") and v[i] is not None)
    top_name = max(((v[i], k) for k, v in table3.items()
                    if k not in ("None", "Joint") and v[i] is not None))[1]
    dgr = table3["DGR"][i]
    print(
        f"{sc}: DGR={dgr:.2f}% rank {rank} of {len(ranked)}; "
        f"best non-baseline={top_name} {best_method:.2f}% (gap {best_method-dgr:.2f} pp); "
        f"above None ({table3['None'][i]:.2f}%) by {dgr-table3['None'][i]:.2f} pp"
    )
