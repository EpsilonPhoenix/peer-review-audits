# Standalone check of Figure S1 (PRISMA flow diagram) counts reported in the paper.
# Database arm: Web of Science 1369, ACM 497, AISeL 50; removals 24 duplicates + 1 ineligible; screened 1903.
# Other-methods arm: forward 4886, backward 597, Salimzadeh 76, Lai 43, Hemmer 18;
# removals 1663 duplicates + 0 ineligible; screened 3223.
db_identified = 1369 + 497 + 50
db_expected_screened = db_identified - 24 - 1
print(f"database_identified={db_identified}")
print(f"database_expected_screened={db_expected_screened} reported_screened=1903 difference_reported_minus_expected={1903-db_expected_screened}")

other_identified = 4886 + 597 + 76 + 43 + 18
other_expected_screened = other_identified - 1663 - 0
print(f"other_identified={other_identified}")
print(f"other_expected_screened={other_expected_screened} reported_screened=3223 expected_minus_reported={other_expected_screened-3223}")
print(f"forward_minus_duplicates={4886-1663}")
print(f"backward_plus_reviews={597+76+43+18}")

print(f"total_identified_as_listed={db_identified+other_identified}")
print(f"total_removals_as_listed={24+1+1663+0}")
print(f"total_expected_screened={db_identified+other_identified-(24+1+1663+0)}")
print(f"total_reported_screened={1903+3223}")

# Downstream reconciliation (for calibration): exclusions by reason.
print(f"database_assessed_check={1903-1500} database_included={403-(76+75+105+92+18+2)}")
print(f"other_assessed_check={3223-2950} other_included={273-(32+48+83+44+9+11+7)}")
print(f"total_included={(403-(76+75+105+92+18+2))+(273-(32+48+83+44+9+11+7))}")
