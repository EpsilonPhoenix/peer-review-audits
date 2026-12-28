# Standalone verification of cohort flow and Table 1 vs text counts
# Numbers embedded verbatim from Abstract, Methods, Results, and Table 1 (Dhingra et al.)
ynhhs_flow = 325319 - 76736 - 15754 - 1544
print(f"YNHHS flow: {ynhhs_flow} vs reported 231285 (diff={ynhhs_flow - 231285})")
print(f"YNHHS deaths: Results=17542 ({100*17542/231285:.2f}%), Table 1=17380 ({100*17380/231285:.2f}%), diff={17542-17380}")
ukb_flow = 42366 - 225
print(f"UKB flow: {ukb_flow} vs Abstract=42741 (diff={42741-ukb_flow}) vs Results/Table 1=42141 (diff={ukb_flow-42141})")
elsa_flow = 15105 - 227 - 58
print(f"ELSA-Brasil flow: {elsa_flow} vs reported 13454 (unaccounted={elsa_flow-13454}, {100*(elsa_flow-13454)/15105:.2f}% of 15105)")
