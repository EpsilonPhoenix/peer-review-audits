# Standalone stdlib check of Nitschke et al. (2020) p-values and F-test
import math

def t_sf_two_tailed(t_abs, df, steps=4000):
    # Exact two-tailed Student-t p-value via Simpson's rule on [0, t_abs]
    c = math.lgamma((df + 1) / 2) - math.lgamma(df / 2) - 0.5 * math.log(df * math.pi)
    pdf = lambda x: math.exp(c) * (1.0 + x * x / df) ** (-(df + 1) / 2)
    h = t_abs / steps
    s = pdf(0.0) + pdf(t_abs)
    for i in range(1, steps):
        s += (4 if i % 2 else 2) * pdf(i * h)
    cdf_half = s * h / 3.0
    return max(0.0, 1.0 - 2.0 * cdf_half)

tests = [
    ("PSWQ ~ SNI size", -3.245, 892, "p < .001 (Table 1: ** p < .01)"),
    ("COVID+PSWQ ~ SNI size", -2.991, 891, "p < .001"),
    ("COVID+PSWQ ~ age", -2.524, 891, "p < .001"),
    ("Mediation CFQ ~ SNI size", -2.938, 892, "p < .001"),
]
for label, t_val, df, rep in tests:
    p = t_sf_two_tailed(abs(t_val), df)
    print(f"{label:26s}: t={t_val:6.3f}, df={df}, exact_p={p:.5f} (reported {rep})")

f_k4 = (0.1248 / 4) / ((1 - 0.1248) / 892)
f_k5 = (0.1248 / 5) / ((1 - 0.1248) / 892)
print(f"COVID-19 worries F from R2=.1248: k=4 -> F={f_k4:.2f}; k=5 -> F={f_k5:.2f} (reported F(4,892)=25.44)")
