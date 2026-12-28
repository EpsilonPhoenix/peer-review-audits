import math

# Eq. (5) relative geometry feature:
# (log(|x_m - x_n| / w_m), log(|y_m - y_n| / h_m), log(w_n / w_m), log(h_n / h_m))
x_m, y_m, w_m, h_m = 100.0, 100.0, 50.0, 50.0
x_n, y_n, w_n, h_n = 100.0, 100.0, 50.0, 50.0  # self-relation m == n
dx = abs(x_m - x_n) / w_m
dy = abs(y_m - y_n) / h_m
print(f"For m==n: |x_m-x_n|/w_m = {dx}, |y_m-y_n|/h_m = {dy}")
try:
    v = math.log(dx)
    print("log(dx) =", v)
except ValueError as e:
    print(f"log(dx) raises ValueError: {e}")
# math.sin(-inf) raises ValueError (IEEE-754 returns NaN)
try:
    print(f"sin(-inf) = {math.sin(-math.inf)}")
except ValueError as e:
    print(f"sin(-inf) raises ValueError: {e}")
