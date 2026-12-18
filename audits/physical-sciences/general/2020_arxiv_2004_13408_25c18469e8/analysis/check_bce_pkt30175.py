"""Standalone check of the printed binary cross-entropy loss.

Printed formula (Outputs and Loss Functions section):
    L_classification = -(1/T) * sum_{t=1}^T y_t*log(yhat_t)
                       + (1-y_t)*log(1-yhat_t)
As typeset, the sum and the leading minus bind only to the first term;
the second term is outside the sum, outside the 1/T average, and is
added rather than subtracted. The second term also contains a free
index t after the sum has closed.

Correct binary cross-entropy:
    L_correct = -(1/T) * sum_{t=1}^T [ y_t*log(yhat_t)
                                       + (1-y_t)*log(1-yhat_t) ]

This script evaluates the literal printed expression for T=1 (so the
free index is t=1) against the correct loss. No local files are read.
"""

import math

def printed_loss_literal(y, yhat):
    # T = 1: -(1/T) * [y*log(yhat)] + (1-y)*log(1-yhat)
    return -(y * math.log(yhat)) + (1 - y) * math.log(1 - yhat)

def correct_bce(y, yhat):
    return -(y * math.log(yhat) + (1 - y) * math.log(1 - yhat))

print("T=1 evaluations (natural log):")
for y, yhat in [(0, 0.9), (0, 0.1), (1, 0.9), (1, 0.1)]:
    p = printed_loss_literal(y, yhat)
    c = correct_bce(y, yhat)
    print(f"y={y} yhat={yhat}: printed_literal={p:.6f} correct_bce={c:.6f} equal={math.isclose(p, c)}")
print()
print("Key case y=0 (event did not occur):")
good = printed_loss_literal(0, 0.1)
bad = printed_loss_literal(0, 0.9)
print(f"printed literal loss for good prediction yhat=0.1: {good:.6f}")
print(f"printed literal loss for bad prediction yhat=0.9:  {bad:.6f}")
print(f"printed loss is negative (impossible for a correct BCE): {bad < 0}")
print(f"minimizing the printed loss prefers the bad prediction: {bad < good}")
print(f"correct BCE for yhat=0.1: {correct_bce(0, 0.1):.6f}; for yhat=0.9: {correct_bce(0, 0.9):.6f}")
print("Conclusion: as printed, the (1-y) term has the wrong sign and sits")
print("outside the sum/average, so minimizing it rewards predicting the")
print("event when it did not occur. Brackets around both terms, under one")
print("negated average, are required.")
