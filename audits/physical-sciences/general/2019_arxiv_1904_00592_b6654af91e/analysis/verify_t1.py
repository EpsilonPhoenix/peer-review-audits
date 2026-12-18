# Numbers hardcoded from the paper: Table 5 best-model F1 values and Table 6 Background F1/recall.
five_table5 = [93.5, 97.2, 88.2, 89.2, 96.4]
background_f1 = 59.90
five_table6_percent = [93.47, 97.22, 88.16, 89.17, 96.35]
background_recall_percent = 48.85
avg5_table5 = sum(five_table5) / len(five_table5)
avg6 = sum(five_table5 + [background_f1]) / 6
avg5_table6 = sum(five_table6_percent) / len(five_table6_percent)
avg6_table6 = sum(five_table6_percent + [background_f1]) / 6
print(f"five_class_average_Table5={avg5_table5:.2f}")
print(f"six_class_average_including_Background={avg6:.2f}")
print(f"inflation_points={avg5_table5 - avg6:.2f}")
print(f"five_class_average_Table6_precise={avg5_table6:.4f}")
print(f"six_class_average_Table6_precise={avg6_table6:.4f}")
print(f"Background_F1={background_f1:.2f} Background_recall={background_recall_percent:.2f}")
