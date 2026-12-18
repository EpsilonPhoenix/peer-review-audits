# Product lists hardcoded from Appendix C3.1 coverage paragraph and Table 4.
# Appendix C3.1: at/above 99% ice-free coverage (2 products)
at_or_above_99 = ["Jena-MLS", "OS-ETHZ-GRaCER"]
# Appendix C3.1: filled by the data provider (3 products)
filled_by_provider = ["JMA-MLR", "LDEO-HPD", "MPI-SOMFFN"]
# Appendix C3.1: remained below 99% coverage and were scaled (4 products)
remained_below_99_scaled = ["CMEMS-LSCE-FFNN", "MPI-SOMFFN", "NIES-NN", "UOx-Watson"]
# Table 4, MPI-SOMFFN row: "The estimate now covers the full ocean domain and the Arctic Ocean extension"
table4_mpi_full_domain = True

all_listed = at_or_above_99 + filled_by_provider + remained_below_99_scaled
distinct_products = sorted(set(all_listed))
overlap_filled_and_scaled = sorted(set(filled_by_provider) & set(remained_below_99_scaled))
overlap_above_and_scaled = sorted(set(at_or_above_99) & set(remained_below_99_scaled))

print(f"at_or_above_99 count = {len(at_or_above_99)}: {at_or_above_99}")
print(f"filled_by_provider count = {len(filled_by_provider)}: {filled_by_provider}")
print(f"remained_below_99_scaled count = {len(remained_below_99_scaled)}: {remained_below_99_scaled}")
print(f"total category slots = {len(all_listed)}")
print(f"distinct products across the three lists = {len(distinct_products)}: {distinct_products}")
print(f"overlap filled_by_provider and remained_below_99_scaled = {overlap_filled_and_scaled}")
print(f"overlap at_or_above_99 and remained_below_99_scaled = {overlap_above_and_scaled}")
print(f"MPI-SOMFFN in filled_by_provider = {'MPI-SOMFFN' in filled_by_provider}")
print(f"MPI-SOMFFN in remained_below_99_scaled = {'MPI-SOMFFN' in remained_below_99_scaled}")
print(f"Table 4 says MPI-SOMFFN covers full ocean domain = {table4_mpi_full_domain}")
print("Conclusion: 9 category slots for 8 distinct products; MPI-SOMFFN is in both the filled group and the remained-below-99%-and-scaled group, while Table 4 describes it as covering the full ocean domain.")
