# Standalone check of Eq. (15) as printed in Section 5.3.
# Hard-coded example: observations y, a perfect prediction, and a constant
# prediction equal to the median observation. b = 1.483 is the factor in Eq. (15).
import statistics

y = [1.0, 2.0, 3.0, 4.0, 10.0]
b = 1.483
perfect = y[:]
constant = [statistics.median(y)] * len(y)

def printed_mad(y, y_pred):
    # Eq. (15) as printed: b * median_i |yhat_i - median(y)|
    return b * statistics.median([abs(p - statistics.median(y)) for p in y_pred])

def mae(y, y_pred):
    return sum(abs(a - p) for a, p in zip(y, y_pred)) / len(y)

def mad_of_errors(y, y_pred):
    errors = [a - p for a, p in zip(y, y_pred)]
    med_e = statistics.median(errors)
    return b * statistics.median([abs(e - med_e) for e in errors])

print("y =", y)
print("median(y) =", statistics.median(y))
print("printed MAD, perfect predictions =", printed_mad(y, perfect))
print("printed MAD, constant median predictions =", printed_mad(y, constant))
print("MAE, perfect predictions =", mae(y, perfect))
print("MAE, constant median predictions =", mae(y, constant))
print("MAD of errors, perfect predictions =", mad_of_errors(y, perfect))
print("MAD of errors, constant median predictions =", mad_of_errors(y, constant))
print("Printed Eq. (15) ranks the constant prediction better than the perfect prediction:", printed_mad(y, constant) < printed_mad(y, perfect))
