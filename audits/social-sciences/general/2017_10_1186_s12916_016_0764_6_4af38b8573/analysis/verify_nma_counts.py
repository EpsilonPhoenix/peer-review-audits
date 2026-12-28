# Abstract vs Results/Table 2: databases searched (>=2)
db_n = 407
print(f"407 / 438 = {db_n/438*100:.2f}% (Results/Table 2: 93%)")
print(f"407 / 456 = {db_n/456*100:.2f}% (Abstract: 84%)")
# Results vs Table 2: duplicate quality appraisal
qa_table2 = [181, 21, 9, 133, 94]
qa_results = [186, 21, 9, 133, 94]
print(f"Table 2 Quality appraisal sum: {sum(qa_table2)} (expected 438)")
print(f"Using Results n=186 gives sum: {sum(qa_results)} (diff +{sum(qa_results)-438})")
assert round(db_n/438*100, 1) == 92.9 and sum(qa_table2) == 438 and sum(qa_results) == 443
print("CONFIRMED: Abstract 84% != 92.9% (or 89.3%), and Results n=186 != Table 2 n=181.")
