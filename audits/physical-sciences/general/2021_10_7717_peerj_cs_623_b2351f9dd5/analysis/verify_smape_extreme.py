# Standalone check of the SMAPE worst-case derivation in Methods.
# The paper reduces SMAPE=2 (worst) to the per-element ratio
#   n(a, b) = |a - b| / (|a| + |b|) = 1   for every element,
# where a is a prediction and b is an actual value.
# Hardcoded cases below use only that definition.

def n(a, b):
    return abs(a - b) / (abs(a) + abs(b))

print("n(0, 5) =", n(0, 5))
print("n(3, 0) =", n(3, 0))
print("n(2, 2) =", n(2, 2))
print("n(5, -5) =", n(5, -5))
try:
    print("n(0, 0) =", n(0, 0))
except ZeroDivisionError:
    print("n(0, 0) = undefined (0/0 ZeroDivisionError)")
print("Xi == Yi when Xi = Yi = 0:", 0 == 0)
print("Paper SMAPE=0 derivation: Xi = Yi is perfect regression")
print("Paper summary lists Xi = 0 and Yi = 0 (twice) as SMAPE worst case")
