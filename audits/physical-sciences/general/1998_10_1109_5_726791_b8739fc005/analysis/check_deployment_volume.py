# Hardcoded numbers quoted from the paper itself:
# Abstract: the deployed check reader "reads several million checks per day".
# Section I: the same NCR system "is reading millions of checks per month".
days_per_month = 365.25 / 12
per_day_minimum = 2_000_000        # conservative floor for "several million"
per_month_minimum = 2_000_000      # conservative floor for "millions ... per month"
implied_per_month = per_day_minimum * days_per_month
print(f"days_per_month={days_per_month:.2f}")
print(f"several-million-per-day implies at least {implied_per_month:,.0f} checks per month")
print(f"ratio to the per-month figure's floor={implied_per_month / per_month_minimum:.1f}x")
print("The two stated volumes differ by more than an order of magnitude.")
