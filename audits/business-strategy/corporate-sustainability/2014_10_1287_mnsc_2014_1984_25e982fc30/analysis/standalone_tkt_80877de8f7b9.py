"""2009 SAM percentages (Tables 2A, 3A, 5A-B, 5D, 6A): 37 vs 74 firms."""
# Low/High % for 37 standard 2009 SAM binary items, in table order.
LOW = [21.6, 21.6, 8.1, 10.8, 2.7, 10.8, 0.0, 2.7, 2.7, 13.5, 8.1, 0.0,
       5.4, 0.0, 0.0, 16.2, 2.7, 10.8, 2.7, 8.1, 8.1, 8.1, 2.7, 5.4,
       5.4, 5.4, 5.4, 2.7, 2.7, 5.4, 2.7, 0.0, 8.1, 5.4, 5.4, 5.4, 10.8]
HIGH = [52.7, 35.1, 17.6, 32.4, 31.1, 45.9, 14.9, 32.4, 18.9, 36.5, 36.5,
        16.2, 32.4, 31.1, 20.3, 54.1, 5.4, 18.9, 8.1, 18.9, 16.2, 14.9,
        6.8, 14.9, 14.9, 14.9, 12.2, 16.2, 5.4, 14.9, 12.2, 5.4, 12.2,
        12.2, 13.5, 25.7, 32.4]


def valid(pcts):
    return [n for n in range(1, 91)
            if all(abs(round(p * n / 100) / n * 100 - p) <= 0.05001
                   for p in pcts)]


vl, vh = valid(LOW), valid(HIGH)
low_nz = [p for p in LOW if p > 0]
low_fail = sum(90 not in valid([p]) for p in low_nz)
high_fail = sum(90 not in valid([p]) for p in HIGH)
low_odd = sum(round(p * 74 / 100) % 2 == 1 for p in low_nz)
high_odd = sum(round(p * 74 / 100) % 2 == 1 for p in HIGH)
print(f"Items: {len(LOW)} Low, {len(HIGH)} High")
print(f"Valid denominators <=90: Low={vl}, High={vh}")
print(f"n=90 fails: {low_fail}/{len(low_nz)} Low, {high_fail}/{len(HIGH)} High")
print(f"Odd multiples of 1/74: Low {low_odd}/{len(low_nz)}, High {high_odd}/37")
print(f"p(all even | n=74) = 0.5^{len(low_nz)} = {0.5 ** len(low_nz):.2e}")
print(f"Respondents: Low 37, High 74, N=111 (reported N=180)")
print(f"Missing of 90: Low {100 * 53 / 90:.1f}%, High {100 * 16 / 90:.1f}%")
cc_soc, cc_env = (19 / 55) / (2 / 35), (24 / 50) / (4 / 33)
zi_soc, zi_env = (19 / 71) / (2 / 88), (24 / 66) / (4 / 86)
print(f"Table 6B ORs 5.395/4.143 vs complete-case {cc_soc:.3f}/{cc_env:.3f}")
print(f"Zero-imputed 90v90 ORs: {zi_soc:.3f}/{zi_env:.3f}")
assert len(LOW) == len(HIGH) == 37
assert vl == [37, 74] and vh == [74]
assert low_fail == 32 and high_fail == 28 and low_odd == 0 and high_odd == 19
