import math

def correlation(x, y):
    mx = sum(x) / len(x)
    my = sum(y) / len(y)
    numerator = sum((a - mx) * (b - my) for a, b in zip(x, y))
    denominator = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return numerator / denominator

# Hardcoded illustrative pairs; no values are taken from the precipitation figure.
observed = [1.0, 2.0, 3.0, 4.0]
predicted = [1.0, 2.0, 3.0, 5.0]
print("n=4 correlation:", round(correlation(observed, predicted), 10))
print("n=200, each pair repeated 50 times, correlation:", round(correlation(observed * 50, predicted * 50), 10))
print("Both variables multiplied by 10, correlation:", round(correlation([10 * v for v in observed], [10 * v for v in predicted]), 10))
print("Sum of squared observed values, base:", sum(v * v for v in observed))
print("Sum of squared observed values, repeated 50 times:", sum(v * v for v in observed * 50))
print("Sum of squared observed values, multiplied by 10:", sum((10 * v) ** 2 for v in observed))
