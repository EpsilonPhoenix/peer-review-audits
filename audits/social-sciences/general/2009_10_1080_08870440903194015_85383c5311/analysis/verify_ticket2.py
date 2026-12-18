# Study 2 Abstract: "reported 44 shared beliefs".
# Study 2 Results: "Forty-four summary beliefs (both shared and idiosyncratic) were identified"
# and "The total number of shared beliefs elicited in the study was 35."
abstract_shared = 44
results_total_summary_shared_plus_idiosyncratic = 44
results_shared_total = 35
implied_idiosyncratic = results_total_summary_shared_plus_idiosyncratic - results_shared_total
overstatement = abstract_shared - results_shared_total
overstatement_pct = overstatement / results_shared_total * 100
print(f"Abstract shared beliefs claimed: {abstract_shared}")
print(f"Results total summary beliefs (shared + idiosyncratic): {results_total_summary_shared_plus_idiosyncratic}")
print(f"Results shared beliefs total: {results_shared_total}")
print(f"Implied idiosyncratic beliefs: {implied_idiosyncratic}")
print(f"Abstract overstatement vs Results shared total: {overstatement} beliefs = {overstatement_pct:.3f}%")
print("Conclusion: 44 is the combined shared+idiosyncratic total, not the shared total (35).")
