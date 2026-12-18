"""Scratch checks for Chapter 5 demand potentials (hardcoded numbers from text)."""
# Land transport ASI central values in 5.3.1: socio-cultural 5%, infrastructure 30%, technology 50%
print("land_transport_reduction_pct", round(100*(1-(1-0.05)*(1-0.30)*(1-0.50)), 2))
# Buildings: socio-cultural about 15%, infrastructure about 20%, technology range 30-70%; midpoint 50% gives printed 66%
print("buildings_reduction_midpoint_pct", round(100*(1-(1-0.15)*(1-0.20)*(1-0.50)), 2))
print("buildings_reduction_range_pct", round(100*(1-0.85*0.80*0.70),1), round(100*(1-0.85*0.80*0.30),1))
# Implied baselines from 5.3.1 paired % and Gt
sectors = {"industry": (28.7,4.4), "food": (44.2,8.0), "land_transport": (66.75,4.6), "buildings": (66.0,6.8)}
for k,(pct,gt) in sectors.items():
    print(k, "implied_baseline_Gt", round(gt/(pct/100),2))
tot4_gt = sum(v[1] for v in sectors.values())
tot4_base = sum(v[1]/(v[0]/100) for v in sectors.values())
print("four_sector_combined_pct", round(100*tot4_gt/tot4_base,2))
tot3 = {k:v for k,v in sectors.items() if k != "industry"}
print("three_sector_combined_pct", round(100*sum(v[1] for v in tot3.values())/sum(v[1]/(v[0]/100) for v in tot3.values()),2))
# Cascade complements in 5.3.2
print("cascade_remaining_pct", [100-x for x in (83,86,87)])
print("steel_purchased_loss_pct_correct", 100-47)
# Table 5.2 spot checks
print("transport_scenario_pct", round(100*(18-2)/18,1))  # 18 to 2 Gt = 88.9% ~89%
print("led_implied_2018_final_EJ_if_40pct_lower", round(245/0.6,1))
