# Standalone check: the paper writes normalization as gamma*(x-mu)/sigma + beta
# and says sigma denotes the variance. Dividing by the variance (instead of
# the standard deviation) does not standardize the data.
import numpy as np

x = np.array([0.0, 2.0, 4.0, 6.0])
mu = x.mean()
variance = x.var()  # population variance
std = x.std()       # population standard deviation = sqrt(variance)

# As written in the paper: sigma = variance, denominator = variance
normalized_by_variance = (x - mu) / variance
# Correct standardization: denominator = standard deviation
normalized_by_std = (x - mu) / std

print(f"x = {x.tolist()}")
print(f"mean = {mu}")
print(f"variance = {variance}")
print(f"standard deviation = {std:.6f}")
print(f"variance after dividing by variance = {normalized_by_variance.var():.6f}")
print(f"variance after dividing by standard deviation = {normalized_by_std.var():.6f}")
print("Dividing by variance standardizes:", bool(normalized_by_variance.var() == 1.0))
assert abs(normalized_by_variance.var() - 1.0) > 0.1
assert abs(normalized_by_std.var() - 1.0) < 1e-9
