# Table V columns (v)-(vi) use CSR measured at year-end 2008.
# The paper defines the crisis period as August 2008-March 2009.
# Count calendar months (inclusive) in each part of the crisis window
# relative to the year-end 2008 measurement date (31 December 2008).

def month_index(year, month):
    return year * 12 + (month - 1)

crisis_start = month_index(2008, 8)   # August 2008
crisis_end = month_index(2009, 3)     # March 2009
measurement = month_index(2008, 12)   # year-end 2008 CSR

total_months = crisis_end - crisis_start + 1
months_before_measurement = measurement - crisis_start + 1  # Aug-Dec 2008
months_after_measurement = crisis_end - measurement         # Jan-Mar 2009

print(f"Crisis window: August 2008 to March 2009 = {total_months} months")
print(f"CSR measurement date: year-end 2008 (December 2008)")
print(f"Crisis months ending before/at measurement (Aug-Dec 2008): {months_before_measurement} of {total_months}")
print(f"Crisis months after measurement (Jan-Mar 2009): {months_after_measurement} of {total_months}")
print("Conclusion: 5 of the 8 crisis months in the Table V CSR2008 regression occurred before the CSR2008 measure was taken, so that column cannot show that pre-determined CSR predicted crisis returns; it overlaps the outcome window.")
