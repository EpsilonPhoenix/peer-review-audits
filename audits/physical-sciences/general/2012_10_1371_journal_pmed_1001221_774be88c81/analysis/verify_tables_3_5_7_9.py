# Audit of arithmetic & prose-vs-table discrepancies across Tables 3, 5, 7, and 9

# 1. Table 5 / sec:s3g: "84 (11+60+1+13) of the 124 (96+28) models"
epv_sum = 11 + 60 + 1 + 13
print(f"Table 5 / sec:s3g: 11+60+1+13 = {epv_sum} (prose says 84)")

# 2. Table 3: Time to event % denominator shift (63 instead of 68)
print(f"Table 3 Continuous: 6/68={6/68*100:.2f}% (rep 9%); Binary: 23/68={23/68*100:.2f}% (rep 34%); Categorical: 8/68={8/68*100:.2f}% (rep 12%)")
print(f"Table 3 Time to event: 30/68={30/68*100:.2f}% vs 30/63={30/63*100:.2f}% (rep 48%)")

# 3. Table 7 & sec:s3i: Primary not reported/unclear (18/48) and multiple imputation (5/69 or 5/71)
print(f"Table 7 Primary not reported/unclear: 18/48 = {18/48*100:.2f}% (rep 35%)")
print(f"Table 7 Multiple imputation: 5/69 = {5/69*100:.2f}%, 5/71 = {5/71*100:.2f}% (Table 7: 7%, prose: 8%)")

# 4. Table 9 / sec:s3k: Internal validation 5 of 14 model development studies
print(f"Table 9 / sec:s3k: 5/14 = {5/14*100:.2f}% vs 5/15 = {5/15*100:.2f}% (prose says 33% of 14)")
