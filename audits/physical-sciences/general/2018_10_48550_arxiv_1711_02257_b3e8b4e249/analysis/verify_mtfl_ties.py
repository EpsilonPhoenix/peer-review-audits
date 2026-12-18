# Hardcoded from Table 3 (Section 7.2) of the paper. Lower is better.
metrics = ["Keypoint Err. (%)", "Failure Rate (%)", "Gender Err. (%)",
           "Smiles Err. (%)", "Glasses Err. (%)", "Pose Err. (%)"]

table_40 = {
    "Equal Weights": [8.3, 27.4, 20.3, 19.2, 8.1, 38.9],
    "Zhang et al. 2014": [8.2, 25.0, None, None, None, None],
    "Kendall et al. 2017": [8.3, 27.2, 20.7, 18.5, 8.1, 38.9],
    "GradNorm alpha=0.3": [8.0, 25.0, 17.3, 16.9, 8.1, 38.9],
}
table_160 = {
    "Equal Weights": [6.8, 15.2, 18.6, 17.4, 8.1, 38.9],
    "Kendall et al. 2017": [7.2, 18.3, 38.1, 18.4, 8.1, 38.9],
    "GradNorm alpha=0.2": [6.5, 14.3, 14.4, 15.4, 8.1, 38.9],
}

strictly_best = 0
ties = 0
worse = 0
for res, table, grad_key in [("40x40", table_40, "GradNorm alpha=0.3"),
                             ("160x160", table_160, "GradNorm alpha=0.2")]:
    grad = table[grad_key]
    for i, metric in enumerate(metrics):
        others = [vals[i] for name, vals in table.items()
                  if name != grad_key and vals[i] is not None]
        best_other = min(others)
        if grad[i] < best_other:
            status = "strictly_best"
            strictly_best += 1
        elif grad[i] == best_other:
            status = "tie"
            ties += 1
        else:
            status = "worse"
            worse += 1
        print(f"{res} {metric}: GradNorm={grad[i]} best_other={best_other} -> {status}")

print(f"strictly_best={strictly_best} ties={ties} worse={worse} total={strictly_best+ties+worse}")
print("Glasses Err. values all methods/resolutions: 8.1 (6/6 entries)")
print("Pose Err. values all methods/resolutions: 38.9 (6/6 entries)")
