# Performance-metrics section: paper Eq. (19) defines MSE as the average squared
# difference (yi - yhat_i)^2, and the text two paragraphs later repeats that.
# The sentence introducing Eq. (19) instead says MSE is "the sum of variance
# and squared predicted missing value". Test that literal reading.
y = [2.0, 4.0]
yhat = [1.0, 1.0]
mse_eq19 = sum((a - b) ** 2 for a, b in zip(y, yhat)) / len(y)
var_y_pop = sum((a - sum(y) / len(y)) ** 2 for a in y) / len(y)
mean_yhat_sq = sum(b * b for b in yhat) / len(yhat)
errors = [a - b for a, b in zip(y, yhat)]
var_err_pop = sum((e - sum(errors) / len(errors)) ** 2 for e in errors) / len(errors)
bias_sq = (sum(errors) / len(errors)) ** 2
print("MSE by Eq. (19) average squared difference:", mse_eq19)
print("Var(y) + mean(yhat^2) [literal sentence reading]:", var_y_pop + mean_yhat_sq)
print("Var(errors) + mean(yhat^2):", var_err_pop + mean_yhat_sq)
print("Correct decomposition Var(errors) + (mean error)^2:", var_err_pop + bias_sq)
print("Literal reading equals MSE:", (var_y_pop + mean_yhat_sq) == mse_eq19)
