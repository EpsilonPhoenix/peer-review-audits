# Abstract (paper): induced missing values at missingness rate of 5% to 20%.
# Experimental text and Tables 4-5 (Iris and ID fan): missing ratios 5%, 10%, 15% only.
abstract_min_percent = 5
abstract_max_percent = 20
tested_rates_percent = [5, 10, 15]  # rows in both Table 4 and Table 5

print(f"abstract_range_percent=({abstract_min_percent}, {abstract_max_percent})")
print(f"tested_rates_in_Tables_4_and_5={tested_rates_percent}")
print(f"max_tested_percent={max(tested_rates_percent)}")
print(f"abstract_max_20_in_tested={20 in tested_rates_percent}")
missing = [r for r in range(abstract_min_percent, abstract_max_percent + 1, 5) if r not in tested_rates_percent]
print(f"rates_in_abstract_steps_of_5_not_tested={missing}")
