import math

def betacf(a, b, x):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > 1e-30 else 1e-30)
    h = d
    for m in range(1, 200):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 / (1.0 + aa * d if abs(1.0 + aa * d) > 1e-30 else 1e-30)
        c = 1.0 + aa / c if abs(1.0 + aa / c) > 1e-30 else 1e-30
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 / (1.0 + aa * d if abs(1.0 + aa * d) > 1e-30 else 1e-30)
        c = 1.0 + aa / c if abs(1.0 + aa / c) > 1e-30 else 1e-30
        del_ = d * c
        h *= del_
        if abs(del_ - 1.0) < 1e-14:
            break
    return h

def betainc(a, b, x):
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    return bt * betacf(a, b, x) / a if x < (a + 1.0) / (a + b + 2.0) else 1.0 - bt * betacf(b, a, 1.0 - x) / b

def pearson_p(r, n):
    df = n - 2
    t2 = (r * r * df) / (1.0 - r * r)
    return betainc(df / 2.0, 0.5, df / (df + t2))

rows = [
    ("NEWS R-1", 0.47, 1e-6, 100, 150),
    ("NEWS R-2", 0.44, 6e-6, 100, 150),
    ("NEWS R-L", 0.48, 1e-6, 100, 150),
    ("DIAL R-1", 0.32, 7.7e-5, 150, 100),
    ("DIAL R-2", 0.30, 1.84e-4, 150, 100),
    ("DIAL R-L", 0.32, 8.1e-5, 150, 100),
]
for label, r, rep_p, n_tab6, n_prose in rows:
    print(f"{label}: r={r:.2f} | rep_p={rep_p:.2e} | p(Table6 N={n_tab6})={pearson_p(r, n_tab6):.2e} | p(Prose N={n_prose})={pearson_p(r, n_prose):.2e}")
