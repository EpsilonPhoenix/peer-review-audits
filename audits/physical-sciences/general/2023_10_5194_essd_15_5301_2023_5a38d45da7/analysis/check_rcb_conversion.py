factor = 3.664
emissions_2023 = 11.1
rows = [(75, 275, 7), (175, 625, 15), (315, 1150, 28)]
for gt_c, gt_co2, years_stated in rows:
    converted = gt_c * factor
    implied_c = gt_co2 / factor
    years_from_gt_c = gt_c / emissions_2023
    print(
        f"{gt_c} Gt C x 3.664 = {converted:.1f} Gt CO2 (stated {gt_co2}); "
        f"{gt_co2} Gt CO2 / 3.664 = {implied_c:.1f} Gt C; "
        f"{gt_c}/11.1 = {years_from_gt_c:.2f} years (stated about {years_stated})"
    )
print(f"IPCC 190 and Forster 155 average in Gt C: {(190 + 155) / 2:.1f}")
print(f"IPCC 690 and Forster 560 average in Gt CO2: {(690 + 560) / 2:.0f}")
print(f"175 Gt C converted minus stated 625 Gt CO2 = {175 * factor - 625:.1f} Gt CO2")
