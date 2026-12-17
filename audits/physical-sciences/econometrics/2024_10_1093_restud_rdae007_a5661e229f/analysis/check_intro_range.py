from decimal import Decimal

# Numbers hardcoded from the paper:
# Introduction: rescaled response is "8-11% for non-durables".
intro_nondurable = (8, 11)
# Table 3 (Section 5.2.3), imputation column:
#   Non-durable MPX = 6.9-10.2%
#   Notional MPC    = 7.8-11.4%
table3_nondurable = (Decimal("6.9"), Decimal("10.2"))
table3_notional = (Decimal("7.8"), Decimal("11.4"))

rounded_nondurable = (round(float(table3_nondurable[0])), round(float(table3_nondurable[1])))
rounded_notional = (round(float(table3_notional[0])), round(float(table3_notional[1])))

print(f"Table 3 non-durable MPX (imputation): {table3_nondurable[0]}-{table3_nondurable[1]}%")
print(f"Rounded to nearest percent: {rounded_nondurable[0]}-{rounded_nondurable[1]}%")
print(f"Table 3 notional MPC (imputation): {table3_notional[0]}-{table3_notional[1]}%")
print(f"Rounded to nearest percent: {rounded_notional[0]}-{rounded_notional[1]}%")
print(f"Introduction-stated non-durable range: {intro_nondurable[0]}-{intro_nondurable[1]}%")
print(f"Low-end overstatement vs Table 3 non-durable: {Decimal(intro_nondurable[0]) - table3_nondurable[0]} percentage points")
print(f"High-end overstatement vs Table 3 non-durable: {Decimal(intro_nondurable[1]) - table3_nondurable[1]} percentage points")
print(f"Introduction range equals rounded notional range: {tuple(intro_nondurable) == rounded_notional}")
print(f"Introduction range equals rounded non-durable range: {tuple(intro_nondurable) == rounded_nondurable}")
