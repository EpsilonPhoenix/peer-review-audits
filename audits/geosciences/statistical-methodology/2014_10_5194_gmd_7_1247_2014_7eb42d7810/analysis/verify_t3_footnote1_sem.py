"""Verify Ticket 3: Footnote 1 defines 'SE of mean' using sample SD formula (missing 1/sqrt(n))."""

import sympy as sp

n = sp.Symbol("n", integer=True, positive=True)
s = sp.Symbol("s", positive=True)  # sqrt(1/(n-1) * sum((e_i - e_bar)^2))

footnote1_se_of_mean = s
true_se_of_mean = s / sp.sqrt(n)
ratio = sp.simplify(footnote1_se_of_mean / true_se_of_mean)

assert ratio == sp.sqrt(n)
print(
    f"Footnote 1 formula gives sample SD s instead of standard error of the mean s/sqrt(n): "
    f"ratio = {ratio} (e.g., 10x too large at n=100, 1000x too large at n=1,000,000)."
)
