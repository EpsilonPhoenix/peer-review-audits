# Hardcoded example counts. Printed formula: OA = (TP+TN)/(FP+FN). Correct proportion: (TP+TN)/(TP+TN+FP+FN).
TP, TN, FP, FN = 80, 10, 5, 5
printed = (TP + TN) / (FP + FN)
correct = (TP + TN) / (TP + TN + FP + FN)
print(f"example_TP_TN_FP_FN={TP},{TN},{FP},{FN}")
print(f"printed_formula_OA={printed:.4f}")
print(f"correct_OA={correct:.4f}")
print(f"printed_percent={printed*100:.1f} correct_percent={correct*100:.1f}")
print("perfect_classifier_printed_denominator_FP_plus_FN=0 (undefined), correct_OA=1.0000")
