from decimal import Decimal, ROUND_HALF_UP

# Table 2 counts and reported percentages, transcribed from the paper.
# Each row: (item, N, [(response, count, reported_percent_str), ...])
ROWS = [
    ("Applicable across different settings", 128, [("Yes", 86, "67.2"), ("Partially", 19, "14.8"), ("No", 2, "1.6"), ("Uncertain", 21, "16.4")]),
    ("Applicable for different types of innovations", 128, [("Yes", 104, "81.3"), ("Partially", 13, "10.2"), ("No", 1, "0.8"), ("Uncertain", 10, "7.8")]),
    ("More complicated than necessary", 127, [("Yes", 20, "15.7"), ("Partially", 54, "42.5"), ("No", 50, "39.4"), ("Uncertain", 3, "2.4")]),
    ("Organized in a logical way that is easy to understand", 127, [("Yes", 73, "57.5"), ("Partially", 50, "39.4"), ("No", 3, "2.4"), ("Uncertain", 1, "0.8")]),
    ("Easy for implementation researchers to use", 127, [("Yes", 64, "50.4"), ("Partially", 57, "44.8"), ("No", 2, "1.6"), ("Uncertain", 4, "3.1")]),
    ("Easy for non-implementation researchers to use", 126, [("Yes", 20, "15.9"), ("Partially", 46, "36.5"), ("No", 37, "29.4"), ("Uncertain", 23, "18.3")]),
    ("Suitable to identify and prioritize determinants", 127, [("Yes", 75, "59.1"), ("Partially", 35, "27.6"), ("No", 9, "7.1"), ("Uncertain", 8, "6.3")]),
    ("Useful for designing implementation strategies", 127, [("Yes", 83, "65.4"), ("Partially", 33, "25.9"), ("No", 4, "3.1"), ("Uncertain", 7, "5.5")]),
    ("Useful for reporting determinants", 125, [("Yes", 96, "76.8"), ("Partially", 21, "16.8"), ("No", 1, "0.8"), ("Uncertain", 7, "5.6")]),
    ("Labeled/explained in a way that is easy to understand", 113, [("Yes", 87, "76.9"), ("No", 10, "8.8"), ("Uncertain", 16, "14.2")]),
    ("Recommendations to add domains/constructs", 106, [("Yes", 44, "41.5"), ("No", 62, "58.5")]),
    ("Recommendations to remove domains constructs", 96, [("Yes", 27, "28.1"), ("No", 69, "71.8")]),
    ("Helps compare findings across studies", 126, [("Yes", 74, "58.7"), ("Partially", 29, "23.0"), ("No", 4, "3.2"), ("Uncertain", 19, "15.1")]),
    ("Helps to advance or build theory", 126, [("Yes", 66, "52.4"), ("Partially", 40, "31.7"), ("No", 6, "4.8"), ("Uncertain", 14, "11.1")]),
]

checked = 0
mismatches = []
for item, n_total, cells in ROWS:
    count_sum = sum(c for _, c, _ in cells)
    assert count_sum == n_total, f"{item}: counts sum to {count_sum}, not {n_total}"
    for response, count, reported in cells:
        checked += 1
        exact = Decimal(count * 100) / Decimal(n_total)
        correct = exact.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        if correct != Decimal(reported):
            mismatches.append(
                f"Table 2 ({item}, {response}): {count}/{n_total} = {float(exact):.4f}% -> {correct}% (reported {reported}%)"
            )

for line in mismatches:
    print(line)
print(f"Mismatches found: {len(mismatches)} of {checked} reported percentages")
assert len(mismatches) == 4
