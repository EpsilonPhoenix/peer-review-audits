# Standalone check of the Methods claim about when R2 can be negative.
# Paper UC4 (hardcoded): actual (1,1,1,1,1,2,3), predicted (1,1,1,1,1,1,1),
# reported R2 = -0.346. Paper UC2 end (hardcoded): actual 1..100, the last
# 10 predictions (91..100) set to 0, reported R2 = -0.0955.
# An unconstrained line fitted exactly on training points (1,1),(2,2),(3,3)
# is y = x; evaluating it on test actuals (3,2,1) gives predictions (1,2,3).

def r2(actual, predicted):
    mean_y = sum(actual) / len(actual)
    sst = sum((y - mean_y) ** 2 for y in actual)
    sse = sum((y - p) ** 2 for y, p in zip(actual, predicted))
    return 1 - sse / sst

print("UC4 R2 =", r2([1, 1, 1, 1, 1, 2, 3], [1, 1, 1, 1, 1, 1, 1]))
uc2_actual = list(range(1, 101))
uc2_end_pred = uc2_actual[:90] + [0] * 10
print("UC2 end R2 =", r2(uc2_actual, uc2_end_pred))
print("Unconstrained y=x fitted on (1,1),(2,2),(3,3), tested on actual (3,2,1): R2 =", r2([3, 2, 1], [1, 2, 3]))
