# Footnote 1, p. 1248: SE = sqrt((1/(n-1)) * sum (e_i - e_bar)^2).
# That formula is the sample standard deviation s, not SEM = s/sqrt(n).
import sympy as sp

n, s = sp.symbols("n s", positive=True)
sem = s / sp.sqrt(n)  # standard error of the mean
ratio = sp.simplify(s / sem)
print(f"Footnote formula / true SEM = {ratio} (symbolic)")
for nn in (100, 1_000_000):  # sample sizes in Table 1, p. 1248
    print(f"n={nn}: overstatement factor sqrt(n)={nn ** 0.5:.0f}")
print("Footnote also conflates E[e_i]=0 with sample mean e_bar=0.")
print("Conclusion: footnote defines s, overstating SEM by sqrt(n).")
