import math

# Counterexample to Theorem 3.2(b) as stated under Assumption 4(a) alone.
# Potential-outcome mean for dose group g under dose l:
#   mu(l|g) = l + (l-g)*sin(1/(l-g)) if l != g, and mu(g|g) = g.
# Untreated trend is 0 for every group, so parallel trends (PT) holds.
# Observed mean m(d) = E[change in Y | D=d] = mu(d|d) = d, which is differentiable with slope 1.
def mu(l, g):
    if l == g:
        return l
    return l + (l - g) * math.sin(1.0 / (l - g))

def att(l, g):
    # ATT(l|g) = E[Y2(l)-Y2(0)|D=g]; mu(0|g) cancels in the difference below.
    return mu(l, g) - mu(0.0, g)

def m(d):
    return mu(d, d)

d = 1.0
print(f"m(d)=d on (0,2); [m(d+h)-m(d)]/h = {(m(d + 0.001) - m(d)) / 0.001:.10f}")
for k in (10, 100, 1000, 10000):
    h1 = 1.0 / (2.0 * math.pi * k)
    h2 = 1.0 / (2.0 * math.pi * k + math.pi / 2.0)
    q1 = (att(d + h1, d) - att(d, d)) / h1
    q2 = (att(d + h2, d) - att(d, d)) / h2
    print(f"k={k} h1 quotient={q1:.10f} h2 quotient={q2:.10f}")
print("Two sequences h->0+ give limits 1 and 2, so the ACRT(d|d) limit does not exist.")
print("Observed slope m'(d)=1 exists, but the Theorem 3.2(b) causal-response derivative does not exist under Assumption 4(a) alone.")
