# Numbers hardcoded from Table 5: best ResUNet-a d7v2 value and next-best external competitor per column.
resunet = {"ImSurface": 93.5, "Building": 97.2, "LowVeg": 88.2, "Tree": 89.2, "Car": 96.4, "AvgF1": 92.9, "OA": 91.5}
next_external = {"ImSurface": 93.3, "Building": 97.0, "LowVeg": 87.8, "Tree": 88.8, "Car": 96.2, "AvgF1": 92.5, "OA": 91.1}
margins = {}
for key in resunet:
    margins[key] = round(resunet[key] - next_external[key], 2)
    print(f"{key}: {resunet[key]:.1f} - {next_external[key]:.1f} = {margins[key]:.2f} points")
print(f"max_margin_points={max(margins.values()):.2f}")
print(f"margins_overall_accuracy_and_average_F1={margins['AvgF1']:.2f},{margins['OA']:.2f}")
