# AUC paragraph: paper defines TPR = TP/(TP+FN) (Eq. 21) and FPR = FP/(FP+TN)
# (Eq. 22), but the preceding sentence calls "the proportion of all negatives
# that are wrongly imputed as positives" the TPR. That proportion is FP/(FP+TN).
TP, FN, FP, TN = 8, 2, 1, 9
tpr = TP / (TP + FN)
fpr = FP / (FP + TN)
print(f"TP={TP} FN={FN} FP={FP} TN={TN}")
print("TPR = TP/(TP+FN) =", tpr)
print("proportion of negatives wrongly called positive = FP/(FP+TN) =", fpr)
print("That proportion equals TPR:", fpr == tpr)
print("That proportion equals FPR (Eq. 22):", fpr == FP / (FP + TN))
