import math
p = 0.959
nominal = 0.95
print(f"Reported minimum Condition 21 coverage: {p*100:.1f}%")
print(f"Nominal level: {nominal*100:.1f}%")
print(f"Excess over nominal: {(p-nominal)*100:.1f} percentage points")
for R in [100, 200, 500, 1000, 2000, 5000, 10000]:
    se = math.sqrt(p*(1-p)/R)
    print(f"R={R}: Monte Carlo SE = {se*100:.2f} percentage points; z = {(p-nominal)/se:.2f}")
R_needed = math.ceil(p*(1-p)*(1.96/(p-nominal))**2)
print(f"Repetitions needed for the 0.9-point excess to reach z=1.96 (single scenario): {R_needed}")
smallest = None
for R in range(1, 5001):
    found = any(95.85 <= 100*k/R < 95.95 or abs(100*k/R-95.95)<1e-12 for k in range(int(0.95*R), int(0.97*R)+2))
    if found:
        smallest = R
        break
print(f"Smallest repetition count that can round to 95.9%: {smallest}")
print("RESULT: without the undisclosed repetition count, the 95.9% claim cannot be judged against the 95% nominal level.")
