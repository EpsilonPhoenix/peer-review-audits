# Standalone GRIM-style check for Table 1 percentages.
# Numbers are hardcoded from the paper itself:
# - Section 3.2: FairEval has 80 open-ended questions.
# - Table 1 percentages: 68.8, 76.3, 70.0, 58.7, 62.5, 53.8, 60.0, 61.3, 63.8.
# - Table 4 adds 55.0. Each percentage is reported to one decimal place.
# A percentage is possible out of 80 only if some integer count/80 rounds
# (half up) to the reported value.
from decimal import Decimal, ROUND_HALF_UP

N = 80
reported = [68.8, 76.3, 70.0, 58.7, 62.5, 53.8, 60.0, 61.3, 63.8, 55.0]


def rounded_pct(count):
    return (Decimal(count * 100) / Decimal(N)).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP
    )


for pct in reported:
    target = Decimal(str(pct))
    candidates = [i for i in range(N + 1) if rounded_pct(i) == target]
    print(f"{pct}% -> integer counts out of 80 that round to it: {candidates}")
print(
    "58.7% has no integer count out of 80; nearest counts are "
    "46/80=57.5% and 47/80=58.8% after rounding to one decimal place."
)
