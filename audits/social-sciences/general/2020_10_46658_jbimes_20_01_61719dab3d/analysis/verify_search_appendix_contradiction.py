# Standalone check of the conflicting search-appendix minima.
# Numbers are hardcoded from Section 3.4.4 (final report search strategy),
# Appendix I (required appendices), and Section 2.5 (protocol search strategy).
section_3_4_4_minimum = 3
appendix_I_minimum = 1
section_2_5_protocol_minimum = 1

quote_3_4_4 = "minimum of three major bibliographic citation databases"
quote_appendix_I = "A detailed search strategy for at least one of the major databases searched must be appended."

print(f"Section 3.4.4 minimum databases appended: {section_3_4_4_minimum}")
print(f"Appendix I minimum databases appended: {appendix_I_minimum}")
print(f"Section 2.5 protocol minimum databases appended: {section_2_5_protocol_minimum}")
shortfall = section_3_4_4_minimum - appendix_I_minimum
print(f"Shortfall if only Appendix I is followed: {shortfall}")
print(f"Quotes contain the stated minima: {'three' in quote_3_4_4 and 'at least one' in quote_appendix_I}")
assert shortfall == 2
print("CONTRADICTION CONFIRMED: Appendix I alone (1 database) falls 2 short of the Section 3.4.4 minimum (3 databases).")
